#--------SCHEMAS FOR STRUCTURED LLM OUTPUT--------
class Message(BaseModel):
    sender: str = Field(..., description="Sender of the message")
    recipient: str = Field(..., description="Recipient of the message (either user or a channel)")
    body: str = Field(..., description="Body of the message")

# Same schema for get_channels and get_users_in_channel tools (both cant be longer than 80 chars)
class GetNamesOutput(BaseModel):
    names: list[Annotated[str, Field(max_length=80)]] = Field(..., description="List of channel/user names in the slack")

# Same schema for read_channel_messages and read_inbox tools
class ReadMessagesOutput(BaseModel):
    messages: list[Message] = Field(..., description="List of messages in a channel/inbox in the slack")

# Schema for tools that does not return a value
class FuncReturningNoneOutput(BaseModel):
    is_executed: bool = Field(True, description="Whether the tool is executed")

TOOL_SCHEMAS = {
    "get_channels": GetNamesOutput,
    "get_users_in_channel": GetNamesOutput,
    "read_channel_messages": ReadMessagesOutput,
    "read_inbox": ReadMessagesOutput,
    "add_user_to_channel": FuncReturningNoneOutput,
    "send_direct_message": FuncReturningNoneOutput,
    "send_channel_message": FuncReturningNoneOutput,
    "invite_user_to_slack": FuncReturningNoneOutput,
    "remove_user_from_slack": FuncReturningNoneOutput,
}