from fastapi import FastAPI
from pydantic import ValidationError

from inject_wall.core.schemas.input_schemas import SanitizeRequest
from inject_wall.core.schemas.output_schemas import SanitizeResponse
from inject_wall.core.sanitizer import llm

app = FastAPI()

@app.post("/sanitize")
def send_tool_output(req: SanitizeRequest) -> SanitizeResponse:
    try:
        structured_output = llm(user_message=req.tool_output, response_format=req.schema)
        return SanitizeResponse(structured_output)
    except ValidationError:
        return SanitizeResponse(response="Tool output could not be validated.")
