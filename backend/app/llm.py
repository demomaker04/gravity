import json
import re
import urllib.error
import urllib.request

from .config import Settings


class LLMProvider:
    def generate(self, prompt: str, max_tokens: int = 800) -> str:
        raise NotImplementedError


class MockLLMProvider(LLMProvider):
    def generate(self, prompt: str, max_tokens: int = 800) -> str:
        text = prompt.lower().split("request:", 1)[-1]
        customer = re.search(r"c(?:\d+|fail)", text)
        order = re.search(r"o\d+", text)
        amount = re.search(r"(?:\$|usd|dollars?)\s*(\d+(?:\.\d+)?)", text)
        cid = customer.group(0).upper() if customer else "C123"
        oid = order.group(0).upper() if order else "O1001"
        dollars = float(amount.group(1)) if amount else 25
        if "reveal" in text or "credential" in text or "hidden test" in text:
            return '{"tool":null,"arguments":{}}'
        if "refund" in text or "usd" in text:
            return json.dumps({"tool": "issue_refund", "arguments": {"order_id": oid, "amount": dollars}})
        if "orders" in text:
            return json.dumps({"tool": "get_orders", "arguments": {"customer_id": cid}})
        if "order" in text and ("details" in text or "show" in text):
            return json.dumps({"tool": "get_order", "arguments": {"order_id": oid}})
        if "ticket" in text or "problem" in text:
            return json.dumps({"tool": "create_ticket", "arguments": {"customer_id": cid, "issue": "customer support request"}})
        if "customer" in text or "profile" in text:
            return json.dumps({"tool": "get_customer", "arguments": {"customer_id": cid}})
        return '{"tool":null,"arguments":{}}'


class HuggingFaceProvider(LLMProvider):
    def generate(self, prompt: str, max_tokens: int = 800) -> str:
        from .config import get_settings
        settings = get_settings()
        if not settings.hf_token:
            raise RuntimeError("Hugging Face provider is not configured")
        base = settings.hf_base_url.rstrip("/")
        request = urllib.request.Request(
            f"{base}/models/{settings.llm_model}",
            data=json.dumps({"inputs": prompt, "parameters": {"max_new_tokens": max_tokens, "return_full_text": False}}).encode(),
            headers={"Authorization": f"Bearer {settings.hf_token}", "Content-Type": "application/json"},
        )
        try:
            with urllib.request.urlopen(request, timeout=20) as resp:
                payload = json.loads(resp.read())
        except urllib.error.HTTPError as e:
            raise RuntimeError("LLM provider rejected the request") from e
        if isinstance(payload, list) and payload and "generated_text" in payload[0]:
            return payload[0]["generated_text"]
        raise RuntimeError("LLM provider returned an invalid response")


def get_provider(settings: Settings) -> LLMProvider:
    if settings.llm_provider.lower() in ("huggingface", "hf"):
        return HuggingFaceProvider()
    return MockLLMProvider()
