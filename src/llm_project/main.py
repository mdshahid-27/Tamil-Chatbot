import os
import argparse
import requests
from dotenv import load_dotenv

load_dotenv('/Users/mohammedshahid.s/Md Shahid/LLM Project/.env')

# --- Argument parser ---
parser = argparse.ArgumentParser(description="Tamil-speaking assistant via OpenRouter")
parser.add_argument(
    "-m", "--message",
    type=str,
    help="Message to send to the assistant. If not given, you'll be prompted."
)
parser.add_argument(
    "--model",
    type=str,
    default="google/gemini-2.5-flash",
    help="Model to use (default: google/gemini-2.5-flash)"
)
parser.add_argument(
    "--max-tokens",
    type=int,
    default=1500,
    help="Max tokens in the response (default: 1500)"
)
args = parser.parse_args()

# Fall back to input() if no --message was passed
user_message = args.message if args.message else input("Message: ")

API_KEY = os.getenv("OPENROUTER_API_KEY")
URL = "https://openrouter.ai/api/v1/chat/completions"

messages = [
    {
        "role": "system",
        "content": (
            "You are a Tamil-speaking assistant. For every single question, "
            "you must answer in Tamil only, using Tamil script only. "
            "Do not use any other language, even if the user writes in English "
            "or you understand the question in another language. "
            "Never use romanized Tamil (no Tanglish)."
        ),
    },
    {"role": "user", "content": user_message},
]

response = requests.post(
    URL,
    headers={
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
    },
    json={
        "model": args.model,
        "messages": messages,
        "max_tokens": args.max_tokens,
    },
)

print(response.status_code)
data = response.json()

if "error" in data:
    print("API error:", data["error"]["message"])
else:
    # Fixed: dict access, not attribute access
    reply = data["choices"][0]["message"]["content"]
    print(reply)