import os
from flask import Flask, request
from openrouter import OpenRouter

app = Flask(__name__)
API_KEY = os.getenv("API_KEY")
URL = "https://ai.hackclub.com/proxy/v1"

@app.post("/xray/index")
def xray():
    prompt = request.get_data(as_text = True)
    client = OpenRouter(
        api_key=API_KEY,
        server_url=URL
    )
    response = client.chat.send(
        model = "qwen/qwen3-32b",
        messages = [
            {
                "role": "user",
                "content": prompt
            }
        ],
        max_tokens = 1500,
        stream = False,
        
    )
    return response.choices[0].message.content or "No response generated. "