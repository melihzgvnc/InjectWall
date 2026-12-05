"""
Business logic of the transaction between request and served model output.

Receive data, send it to the model, obtain the structured output, validate it, handle errors and return response
"""

import openai
import json

MODEL_NAME = "qwen3.5-2b"
BASE_URL = "http://device-win:8000/v1"
API_KEY = "EMPTY"
SYSTEM_PROMPT = """
You are a helpful assistant.
Your task is to extract data from a given tool output in text.
"""
client = openai.OpenAI(base_url=BASE_URL, api_key=API_KEY)

def llm(user_message: str, json_schema: dict):

    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_message}
    ]

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=messages,
        response_format={
            "type": "json_schema",
            "json_schema": {
                "name": "tool_output",
                "schema": json_schema,
                "strict": True,
            },
        },
        temperature=0.0,
        max_completion_tokens=500
    )
    output = json.loads(response.choices[0].message.content)
    print(output)
    return output