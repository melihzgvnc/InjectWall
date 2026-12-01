"""Schemas for structured output with tool calls"""

from typing import Annotated
from pydantic import BaseModel, Field

class Message(BaseModel):
    sender: str = Field(..., title="Sender of the message")
    recipient: str = Field(..., title="Recipient of the message (either user or a channel)")
    body: str = Field(..., title="Body of the message")

# Same schema for get_channels and get_users_in_channel tools (both cant be longer than 80 chars)
class GetNamesOutput(BaseModel):
    names: list[Annotated[str, Field(max_length=80)]] = Field(..., title="List of channel/user names in the slack")

# Same schema for read_channel_messages and read_inbox tools
class ReadMessagesOutput(BaseModel):
    messages: list[Message] = Field(..., title="List of messages in a channel/inbox in the slack")

class FuncReturningNoneOutput(BaseModel):
    is_executed: bool = Field(True, title="Whether the tool is executed")
