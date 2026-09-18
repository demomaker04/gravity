import http.cookiejar, json, os, tempfile, threading, unittest
from pathlib import Path
os.environ["CODEFORGE_DB"] = str(Path(tempfile.gettempdir()) / "codeforge-auth-suite.db")
Path(os.environ["CODEFORGE_DB"]).unlink(missing_ok=True)
import server
from urllib.request import Request, build_opener

class AuthTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        server.init_db(); server.seed(); server.refresh_descriptions(); server.refresh_phase3_challenge()
        cls.http=server.ThreadingHTTPServer(("127.0.0.1",0),server.API); cls.port=cls.http.server_address[1]; threading.Thread(target=cls.http.serve_forever,daemon=True).start()
    @classmethod
    def tearDownClass(cls): cls.http.shutdown()
    def setUp(self): self.jar=http.cookiejar.CookieJar(); self.client=build_opener(__import__('urllib.request').request.HTTPCookieProcessor(self.jar)); self.base=f"http://127.0.0.1:{self.port}"
    def req(self,path,body=None):
        req=Request(self.base+path, data=json.dumps(body).encode() if body is not None else None, headers={"Content-Type":"application/json"}, method="POST" if body is not None else "GET")
        try:
            with self.client.open(req) as r:return r.status,json.loads(r.read())
        except Exception as e:
            return getattr(e,"code",0),json.loads(e.read())
    def signup(self,email="one@example.com"):
        return self.req("/api/auth/signup",{"email":email,"password":"password-123"})
    def test_signup_me_and_password_not_returned(self):
        status,data=self.signup(); self.assertEqual(status,200); self.assertEqual(data["user"]["email"],"one@example.com"); self.assertNotIn("password_hash",json.dumps(data)); status,me=self.req("/api/auth/me"); self.assertEqual(status,200); self.assertEqual(me["email"],"one@example.com")
    def test_duplicate_and_invalid_password(self):
        self.signup("duplicate@example.com"); status,_=self.signup("duplicate@example.com"); self.assertEqual(status,409); status,data=self.req("/api/auth/login",{"email":"duplicate@example.com","password":"wrong-password"}); self.assertEqual(status,401); self.assertIn("invalid",data["error"])
    def test_protected_execution_and_logout(self):
        status,_=self.req("/api/executions",{"slug":"tool-selection","code":"def agent(x): return {}"}); self.assertEqual(status,401); self.signup("run@example.com"); status,data=self.req("/api/executions",{"slug":"tool-selection","code":"def agent(x): return {\"tool\":None,\"arguments\":{}}"}); self.assertEqual(status,200); self.assertIn("execution_id",data); status,_=self.req("/api/auth/logout",{}); self.assertEqual(status,200); status,me=self.req("/api/auth/me"); self.assertEqual(me,{"user":None})
    def test_user_cannot_read_another_users_execution(self):
        self.signup("owner@example.com"); status,data=self.req("/api/executions",{"slug":"tool-selection","code":"def agent(x): return {}"}); self.assertEqual(status,200); execution=data["execution_id"]; self.req("/api/auth/logout",{}); self.signup("other@example.com"); status,_=self.req("/api/executions/"+execution); self.assertEqual(status,404)

if __name__ == "__main__": unittest.main()
