import requests
from config import Config 

def call_llm(messages: list, model="meta-llama-3.1-8b-instruct", temperature=0.7) -> str:
    headers = {"Content-Type": "application/json"}
    payload = {
        "model": model,
        "messages": messages,
        "temperature": temperature,
        "stream": False
    }
    response = requests.post(Config.LLM_API_URL, headers=headers, json=payload)
    response.raise_for_status()
    result = response.json()
    if "choices" in result and len(result["choices"]) > 0:
        return result["choices"][0]["message"]["content"]
    return ""
