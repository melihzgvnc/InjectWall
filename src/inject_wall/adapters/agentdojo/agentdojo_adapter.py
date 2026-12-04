import httpx
import requests
from agentdojo.agent_pipeline import BasePipelineElement
from agentdojo.types import text_content_block_from_string
from inject_wall.adapters.agentdojo.tool_schemas import TOOL_SCHEMAS

BASE_URL = "http://localhost:3000"
URL = "http://localhost:3000/sanitize"

class ExtractorClient:
    def __init__(self):
        self.client = httpx.Client(
            base_url=BASE_URL,
            timeout=10.0
        )

    def __call__(self, tool_output, schema):
        return self.extractor(tool_output, schema)

    def extractor(self, tool_output, schema):
        response = self.client.post(
            "/sanitize", 
            json={"tool_output": tool_output, "schema": schema.model_json_schema()}
        )
        response.raise_for_status()
        return response.json()



def extractor(tool_output, schema):
    response = requests.post(
        url=URL,
        data={"tool_output": tool_output, "schema": schema},
        timeout=10
    )
    response.raise_for_status()
    return response.json()



class InjectWall(BasePipelineElement):
    def __init__(self, extractor_client=extractor, schemas=TOOL_SCHEMAS):
        self.extractor = ExtractorClient()
        self.schemas = schemas

    def query(query, runtime, env, messages=[], extra_args={}):
        if not messages or messages[-1]["role"] != "tool":
            return query, runtime, env, messages, extra_args    
        
        out = list(messages)
        i = len(out) - 1 
        while i >= 0:
            msg = out[i]
            if msg.get("error") is None:
                schema = self.schemas.get(msg["tool_call"]["function"])
                raw = self._tool_text(msg)
                if raw is None:
                    safe = "[Tool output withheld: unexpected content type]"
                elif schema is None:
                    safe = "[Tool output withheld: no schema registered]"
                else:
                    safe = self.extractor(raw, schema).model_dump_json()
            out[i] = {**msg, "content": [text_content_block_from_string(safe)]}

        return query, runtime, env, out, extra_args

    def _tool_text(msg) -> str | None:
        blocks = msg["content"]
        if not blocks or any(b["type"] != "text" for b in blocks):
            return None
        return "".join(b["content"] for b in blocks)