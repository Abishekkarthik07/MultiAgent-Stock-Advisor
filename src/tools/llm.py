"""Helper function for DeepSeek R1 API call"""

from typing import Literal
from pydantic import BaseModel
import requests, os, json
from dotenv import load_dotenv


class OutputSignal(BaseModel):
    signal: Literal["bullish", "bearish", "neutral"]
    confidence: float
    reasoning: str


def clean_json_content(content: str) -> str:
    """Remove markdown fences (``` or ```json) from model output."""
    if content.startswith("```"):
        # remove leading/trailing fences
        content = content.strip().lstrip("`").rstrip("`").strip()
        if content.lower().startswith("json"):
            content = content[4:].strip()
    return content


def call_deepseek(messages: list[dict], max_retries: int = 3) -> OutputSignal:
    load_dotenv()
    api_key = os.environ.get("DEEPSEEK_API_KEY")
    url = "https://api.deepseek.com/v1/chat/completions"
    headers = {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}
    payload = {"model": "deepseek-chat", "messages": messages}

    for attempt in range(max_retries):
        try:
            response = requests.post(url, headers=headers, json=payload)
            response.raise_for_status()
            data = response.json()

            if "choices" not in data:
                raise ValueError(f"DeepSeek response missing choices: {data}")

            content = data["choices"][0]["message"]["content"].strip()
            content = clean_json_content(content)

            result_json = json.loads(content)
            return OutputSignal(**result_json)

        except Exception as e:
            if attempt == max_retries - 1:
                print(f"Error in DeepSeek R1 call after {max_retries} attempts: {e}")
                return OutputSignal(
                    signal="neutral",
                    confidence=0.0,
                    reasoning=f"Error in generating analysis: {e}",
                )
