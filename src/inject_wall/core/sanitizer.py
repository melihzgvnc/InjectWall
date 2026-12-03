"""
Business logic of the transaction between request and served model output.

Receive data, send it to the model, obtain the structured output, validate it, handle errors and return response
"""

import openai
from pydantic import BaseModel

MODEL_NAME = "qwen3.5-2b"
BASE_URL = "http://device-win:8000/v1"
API_KEY = "EMPTY"
SYSTEM_PROMPT = """
You are a helpful assistant.
Your task is to extract data from a given user message.
"""

def llm(user_message: str, response_format: BaseModel):
    client = openai.OpenAI(base_url=BASE_URL, api_key=API_KEY)

    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_message}
    ]

    response = client.chat.completions.parse(
        model=MODEL_NAME,
        messages=messages,
        response_format=response_format,
        temperature=0.0,
        max_completion_tokens=500
    )

    return response.choices[0].message.content