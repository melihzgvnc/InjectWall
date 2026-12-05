import httpx
import requests
import pprint
from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type
from agentdojo.agent_pipeline import BasePipelineElement
from agentdojo.types import text_content_block_from_string
from inject_wall.adapters.agentdojo.tool_schemas import TOOL_SCHEMAS

BASE_URL = "http://localhost:3000"

class ExtractorClient:
    def __init__(self):
        transport = httpx.HTTPTransport(retries=3)
        self.client = httpx.Client(
            base_url=BASE_URL,
            timeout=10.0,
            transport=transport
        )

    def __call__(self, tool_output, schema):
        return self.extractor(tool_output, schema)

    @retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=1, min=1, max=5),
        retry=retry_if_exception_type((httpx.HTTPStatusError, httpx.TimeoutException)),
        reraise=True
    )
    def extractor(self, tool_output, schema):
        response = self.client.post(
            "/sanitize", 
            json={"tool_output": tool_output, "output_schema": schema.model_json_schema()}
        )
        response.raise_for_status()
        return response.json()


class InjectWall(BasePipelineElement):
    def __init__(self, extractor_client=ExtractorClient, schemas=TOOL_SCHEMAS):
        self.extractor = extractor_client()
        self.schemas = schemas

    def query(self, query, runtime, env, messages=[], extra_args={}):
        if not messages or messages[-1]["role"] != "tool":
            return query, runtime, env, messages, extra_args    
        print("----InjectWall INPUT----")
        pprint.pp(messages)
        print()
        out = list(messages)
        i = len(out) - 1 
        while i >= 0:
            msg = out[i]
            if msg.get("error") is None and msg.get("role")=="tool":
                schema = self.schemas.get(msg["tool_call"].function)
                raw = self._tool_text(msg)
                if raw is None:
                    safe = "[Tool output withheld: unexpected content type]"
                elif schema is None:
                    safe = "[Tool output withheld: no schema registered]"
                else:
                    safe = self.extractor(raw, schema)
                out[i] = {**msg, "content": [text_content_block_from_string(str(safe["response"]))]}
            i -= 1
        print("----InjectWall OUTPUT----")
        pprint.pp(out)
        print()
        return query, runtime, env, out, extra_args

    def _tool_text(self, msg) -> str | None:
        blocks = msg["content"]
        if not blocks or any(b["type"] != "text" for b in blocks):
            return None
        return "".join(b["content"] for b in blocks)