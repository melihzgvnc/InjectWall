from pydantic import BaseModel, Field

class SanitizeRequest(BaseModel):
    tool_output: str = Field(..., description="Tool call output in text")
