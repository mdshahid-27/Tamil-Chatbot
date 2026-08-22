import os
import requests
from dotenv import load_dotenv
from pydantic import BaseModel

import json
DATA = 'src/llm_project/memory.json'


def load_data():
    with open(DATA, 'r') as f:
        return json.load(f)


def save_data(data):
    with open(DATA, 'w') as f:
        json.dump(data, f, indent=4)

class Chat(BaseModel):
    role : str
    content : str



from fastapi import FastAPI

app = FastAPI(title='Simple ChatBot')


load_dotenv('/Users/mohammedshahid.s/Md Shahid/LLM Project/.env')

API_KEY = os.getenv("OPENROUTER_API_KEY")
URL = "https://openrouter.ai/api/v1/chat/completions"


@app.post("/chat")
def chat(data: Chat):
    temp = load_data()
    temp.append(data.model_dump())
    save_data(temp)

    prompt = (
        f"See this is here only for context, not the actual query — "
        f"these are memory entries paired with role and content: {temp[-5:]}. "
        f"The main query is: {data.content}"
    )

    response = requests.post(
        url=URL,
        headers={
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json",
        },
        data=json.dumps({
            "model": "google/gemma-4-26b-a4b-it:free",
            "messages": [{"role": "user", "content": prompt}],
            "reasoning": {"enabled": True}
        })
    )

    result = response.json()
    print(result)
    if "error" in result:
        return {"API error": result["error"]["message"]}
    return {"reply": result["choices"][0]["message"]["content"]}


data = Chat(role = "user",content = "Hello")
chat(data)