import os
import dotenv
import httpx
import spaces

dotenv.load_dotenv()

API_URL = "https://api.openai.com/v1/chat/completions"
# API_KEY = os.getenv("OPENAI_API_KEY")

from openai import OpenAI

client = OpenAI()
@spaces.GPU
def get_openai_response(prompt: str) -> str:
    response = client.chat.completions.create(model="gpt-4.1-mini", messages=[
        {"role": "user", "content": prompt}
    ])
    return response.choices[0].message.content

#######
'''
def get_chatgpt_response(messages):
    headers = {
        "Authorization": f"Bearer {os.environ.get('OPENAI_API_KEY')}",
        "Content-Type": "application/json"
    }
    data = {
        "model": "gpt-4",
        "messages": messages
    }

    response = httpx.post(API_URL, data=data)
    response.raise_for_status()
    return response.json()
    '''