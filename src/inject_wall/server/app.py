from fastapi import FastAPI

from pydantic import ValidationError
import openai
from inject_wall.core.schemas.input_schemas import SanitizeRequest
from inject_wall.core.schemas.output_schemas import SanitizeResponse
from inject_wall.core.sanitizer import llm

app = FastAPI()


@app.get("/health")
def health():
    return {"Health": "OK"}

@app.post("/sanitize")
def send_tool_output(req: SanitizeRequest) -> SanitizeResponse:
    try:
        structured_output = llm(user_message=req.tool_output, json_schema=req.output_schema)
        return SanitizeResponse(response=structured_output)
    except ValidationError:
        return SanitizeResponse(response="Tool output could not be validated.")

@app.get("/models")
def get_models():
    BASE_URL = "http://device-win:8000/v1"
    API_KEY = "EMPTY"
    client = openai.OpenAI(base_url=BASE_URL, api_key=API_KEY)

    return {"models": client.models.list()}