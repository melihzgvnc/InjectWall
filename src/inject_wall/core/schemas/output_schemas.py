"""Schemas for structured output with tool calls"""

from pydantic import BaseModel, Field

# --------ENDPOINT SCHEMAS--------
# Response schema for /sanitize
class SanitizeResponse(BaseModel):
    response: dict | str = Field(..., description="Tool response")