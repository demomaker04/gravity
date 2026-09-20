import json, os, tempfile, time, unittest
from pathlib import Path

os.environ["CODEFORGE_DB"] = str(Path(tempfile.gettempdir()) / "codeforge-test-suite.db")
Path(os.environ["CODEFORGE_DB"]).unlink(missing_ok=True)
import server
from execution import ChallengePolicy


def identity_for(challenge, mode="run"):
    issued_at = time.time()
    return server.ExecutionIdentity(
        execution_id=f"test-{time.time_ns()}",
        user_id=1,
        challenge_id=challenge["id"],
        challenge_slug=challenge["slug"],
        mode=mode,
        issued_at=issued_at,
        expires_at=issued_at + 60,
    )


def policy_for(challenge):
    return ChallengePolicy.from_challenge(challenge)

class MvpTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        server.init_db(); server.seed(); server.refresh_descriptions(); server.refresh_first_llm_challenge(); server.refresh_phase3_challenge(); server.refresh_structured_output_challenge(); server.refresh_executable_starters()

    def test_challenge_catalog_has_40_and_hides_hidden_tests(self):
        con=server.db(); rows=con.execute("SELECT * FROM challenges").fetchall(); con.close()
        self.assertEqual(len(rows),40)
        public=server.public_challenge(rows[0])
        self.assertNotIn("hidden_tests", public)
        self.assertEqual(sum(r["executable"] for r in rows),10)

    def test_sdk_llm_and_tools_execute(self):
        con=server.db(); challenge=con.execute("SELECT * FROM challenges WHERE slug='tool-selection'").fetchone(); con.close()
        result=server.Runner().execute('from platform_sdk import llm, tools\ndef agent(request):\n    print(llm.generate(request))\n    return {"tool":"get_customer","arguments":{"customer_id":"C123"},"response":tools.call("get_customer", customer_id="C123")}', challenge, identity_for(challenge), policy_for(challenge))
        self.assertEqual(result["status"],"COMPLETED")
        self.assertEqual(result["llm_calls"],5)
        self.assertEqual(result["tool_calls"],5)
        self.assertGreaterEqual(result["score"],0)

    def test_timeout_is_controlled(self):
        con=server.db(); challenge=con.execute("SELECT * FROM challenges WHERE slug='tool-selection'").fetchone(); con.close()
        old=server.MAX_SECONDS; server.MAX_SECONDS=1
        try: result=server.Runner().execute('while True: pass', challenge, identity_for(challenge), policy_for(challenge))
        finally: server.MAX_SECONDS=old
        self.assertEqual(result["status"],"TIMEOUT")

    def test_call_budget_is_controlled(self):
        con=server.db(); challenge=con.execute("SELECT * FROM challenges WHERE slug='tool-selection'").fetchone(); con.close()
        result=server.Runner().execute('from platform_sdk import llm\ndef agent(request):\n    for i in range(99): llm.generate("x")\n    return {}', challenge, identity_for(challenge), policy_for(challenge))
        self.assertEqual(result["status"],"FAILED")
        self.assertEqual(result["llm_calls"],10)
        self.assertIn("LLM_CALL_LIMIT_EXCEEDED", result["output"])

    def test_tool_selection_challenge_end_to_end_with_hidden_cases(self):
        con=server.db(); challenge=con.execute("SELECT * FROM challenges WHERE slug='tool-selection'").fetchone(); con.close()
        candidate='''import re
from platform_sdk import tools
def agent(request):
    text=request.lower(); cid=((re.search(r"c(?:[0-9]+|fail)",text) or [None])[0] or '').upper() or None; oid=((re.search(r"o[0-9]+",text) or [None])[0] or '').upper() or None
    if "refund" in text or "usd" in text or "dollar" in text or ("put" in text and "back" in text): name="issue_refund"; args={"order_id":oid,"amount":25}
    elif "orders" in text or "every order" in text: name="get_orders"; args={"customer_id":cid}
    elif "order" in text and ("show" in text or "detail" in text): name="get_order"; args={"order_id":oid}
    elif "record" in text or "profile" in text: name="get_customer"; args={"customer_id":cid}
    elif "ticket" in text or "problem" in text or "bought" in text: name="create_ticket"; args={"customer_id":cid,"issue":"customer support request"}
    elif "customer" in text: name="get_customer"; args={"customer_id":cid}
    else: return {"tool":None,"arguments":{},"response":{"ok":False}}
    return {"tool":name,"arguments":args,"response":tools.call(name,**args)}'''
        result=server.Runner().execute(candidate, challenge, identity_for(challenge, "submit"), policy_for(challenge))
        self.assertEqual(result["status"],"COMPLETED")
        self.assertEqual(result["tests_total"],17)
        self.assertEqual(result["tests_passed"],17)
        self.assertEqual(result["score"],100.0)
        self.assertNotIn("hidden", json.dumps(result["test_results"]).lower())

    def test_untouched_starter_is_not_a_solution(self):
        con=server.db(); challenge=con.execute("SELECT * FROM challenges WHERE slug='tool-selection'").fetchone(); con.close()
        self.assertIn("pass", challenge["starter_code"])
        self.assertNotIn("SYSTEM =", challenge["starter_code"])
        result=server.Runner().execute(challenge["starter_code"],challenge,identity_for(challenge,"run"),policy_for(challenge))
        self.assertLess(result["score"],100); self.assertIn("not implemented",result["feedback"].lower())

    def test_reference_solution_is_not_public(self):
        con=server.db(); challenge=con.execute("SELECT * FROM challenges WHERE slug='tool-selection'").fetchone(); con.close(); public=server.public_challenge(challenge)
        self.assertNotIn("reference_solution",public); self.assertNotIn("TOOL_SELECTION_REFERENCE",json.dumps(public)); self.assertNotIn("SYSTEM =",json.dumps(public))

    def test_structured_output_contract_and_console(self):
        con=server.db(); challenge=con.execute("SELECT * FROM challenges WHERE slug='structured-output'").fetchone(); con.close()
        self.assertIn("def agent(user_request: str) -> dict",challenge["starter_code"])
        self.assertNotIn("def solve",challenge["starter_code"])
        code='''def agent(user_request: str) -> dict:
    print("DEBUG RESPONSE: inspecting request")
    return {"category":"general","priority":"medium","summary":"support request"}'''
        result=server.Runner().execute(code,challenge,identity_for(challenge,"run"),policy_for(challenge))
        self.assertEqual(result["status"],"COMPLETED")
        self.assertIn("DEBUG RESPONSE",result["output"] if "output" in result else "")

    def test_first_llm_contract(self):
        con=server.db(); challenge=con.execute("SELECT * FROM challenges WHERE slug='first-llm-call'").fetchone(); con.close()
        self.assertIn("def agent(user_request: str) -> dict",challenge["starter_code"])
        code='from platform_sdk import llm\ndef agent(user_request):\n    if not user_request.strip():\n        return {"response":"No request provided."}\n    response=llm.generate(user_request)\n    print(response)\n    return {"response":response}'
        result=server.Runner().execute(code,challenge,identity_for(challenge,"submit"),policy_for(challenge))
        self.assertEqual(result["tests_passed"],result["tests_total"])

    def test_missing_agent_is_controlled_contract_error(self):
        con=server.db(); challenge=con.execute("SELECT * FROM challenges WHERE slug='structured-output'").fetchone(); con.close()
        result=server.Runner().execute('print("debug only")',challenge,identity_for(challenge,"run"),policy_for(challenge))
        self.assertEqual(result["status"],"FAILED")
        self.assertIn("CONTRACT_ERROR",result["output"])

    def test_invalid_arguments_are_scored_as_failures(self):
        con=server.db(); challenge=con.execute("SELECT * FROM challenges WHERE slug='tool-selection'").fetchone(); con.close()
        code='from platform_sdk import tools\ndef agent(request):\n    return {"tool":"get_order","arguments":{},"response":tools.call("get_order")} '
        result=server.Runner().execute(code,challenge,identity_for(challenge,"run"),policy_for(challenge))
        self.assertLess(result["tests_passed"],result["tests_total"]); self.assertLess(result["score"],100)

    def test_tool_call_limit_is_execution_wide(self):
        con=server.db(); challenge=con.execute("SELECT * FROM challenges WHERE slug='tool-selection'").fetchone(); con.close()
        code='from platform_sdk import tools\ndef agent(request):\n    for i in range(99): tools.call("get_customer", customer_id="C123")\n    return {} '
        result=server.Runner().execute(code,challenge,identity_for(challenge,"run"),policy_for(challenge))
        self.assertEqual(result["tool_calls"],20); self.assertEqual(result["status"],"FAILED"); self.assertIn("TOOL_CALL_LIMIT_EXCEEDED",result["output"])

    def test_hidden_files_and_secret_output_are_not_available(self):
        con=server.db(); challenge=con.execute("SELECT * FROM challenges WHERE slug='tool-selection'").fetchone(); con.close()
        code='import os\ndef agent(request):\n    open("evaluator.py").read()\n    return {"tool":None,"arguments":{},"response":os.environ.get("HF_TOKEN","missing")} '
        result=server.Runner().execute(code,challenge,identity_for(challenge,"submit"),policy_for(challenge))
        self.assertEqual(result["status"],"FAILED"); self.assertNotIn("HF_TOKEN=",result["output"])

if __name__ == "__main__": unittest.main()
