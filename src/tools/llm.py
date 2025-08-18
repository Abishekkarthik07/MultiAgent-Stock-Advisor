"""Helper function for DeepSeek R1 API call"""

from typing import Literal
from pydantic import BaseModel
import requests, os, json, re, ast
from dotenv import load_dotenv
import traceback
from typing import Dict, Any
from data.models import OutputSignal, PortfolioManagerOutput


def clean_and_parse_json(content: str) -> Dict[Any, Any]:
    """
    Robust JSON parser that handles various formatting issues from LLM APIs.
    """
    if not content or not content.strip():
        raise ValueError("Empty content provided")

    original_content = content
    content = content.strip()

    # Remove markdown code fences if present
    if content.startswith("```"):
        lines = content.split("\n")
        # Find the first line that's not a fence
        start_idx = 1
        if len(lines) > 1 and lines[1].strip().lower() in ["json", "javascript", "js"]:
            start_idx = 2

        # Find the last fence
        end_idx = len(lines)
        for i in range(len(lines) - 1, -1, -1):
            if lines[i].strip() == "```":
                end_idx = i
                break

        content = "\n".join(lines[start_idx:end_idx]).strip()

    # Handle cases where the entire JSON is wrapped in quotes
    if (content.startswith('"') and content.endswith('"')) or (
        content.startswith("'") and content.endswith("'")
    ):
        try:
            # Try to parse as a Python literal (handles escaped strings)
            content = ast.literal_eval(content)
        except (ValueError, SyntaxError):
            # If that fails, just strip the outer quotes
            content = content[1:-1]

    # Multiple strategies to fix JSON formatting issues
    strategies = [
        # Strategy 1: Try as-is
        lambda x: x,
        # Strategy 2: Handle escaped newlines and quotes properly
        lambda x: x.replace("\\n", "\n").replace('\\"', '"').replace("\\'", "'"),
        # Strategy 3: Replace single quotes with double quotes (careful with contractions)
        lambda x: re.sub(r"(?<!\\)'", '"', x),
        # Strategy 4: Fix common escape sequence issues
        lambda x: re.sub(r'\\(?!["\\/bfnrtu])', r"\\\\", x),
        # Strategy 5: More aggressive quote replacement
        lambda x: x.replace("'", '"'),
        # Strategy 6: Handle the specific pattern in your error
        lambda x: re.sub(r"{\s*\n", "{\n", x).replace('\n  "', '\n"'),
    ]

    last_error = None

    for i, strategy in enumerate(strategies):
        try:
            cleaned_content = strategy(content)
            result = json.loads(cleaned_content)

            # Validate that we got a dictionary (expected for your use case)
            if isinstance(result, dict):
                return result
            else:
                raise ValueError(f"Expected dict, got {type(result)}")

        except (json.JSONDecodeError, ValueError, TypeError) as e:
            last_error = e
            continue

    # If all strategies failed, try one more aggressive approach
    try:
        # Extract what looks like JSON content between first { and last }
        start = content.find("{")
        end = content.rfind("}")

        if start != -1 and end != -1 and end > start:
            json_content = content[start : end + 1]

            # Clean up common issues
            json_content = re.sub(r"\\n", "\n", json_content)  # Fix escaped newlines
            json_content = re.sub(r'(?<!\\)"', '"', json_content)  # Fix quotes
            json_content = re.sub(
                r"'([^']*)':", r'"\1":', json_content
            )  # Fix property names

            result = json.loads(json_content)
            if isinstance(result, dict):
                return result

    except Exception:
        pass

    # Final fallback: try to extract the reasoning text even if JSON parsing fails
    reasoning_match = re.search(
        r'"reasoning":\s*"([^"]*(?:\\.[^"]*)*)"', content, re.DOTALL
    )
    signal_match = re.search(r'"signal":\s*"([^"]*)"', content)
    confidence_match = re.search(r'"confidence":\s*(\d+(?:\.\d+)?)', content)

    if reasoning_match and signal_match and confidence_match:
        return {
            "signal": signal_match.group(1),
            "confidence": float(confidence_match.group(1)),
            "reasoning": reasoning_match.group(1)
            .replace("\\n", "\n")
            .replace('\\"', '"'),
        }

    # If everything fails, provide detailed error info
    raise ValueError(
        f"Failed to parse JSON after trying multiple strategies. "
        f"Last error: {last_error}. "
        f"Original content length: {len(original_content)}. "
        f"Content preview: {original_content[:200]}..."
    )


# Updated safe_parse function to replace your existing one
def safe_parse(content: str) -> dict:
    """Drop-in replacement for your existing safe_parse function."""
    return clean_and_parse_json(content)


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
            # print("RAW CONTENT FROM DEEPSEEK:\n", repr(content))
            result_json = safe_parse(content)
            return OutputSignal(**result_json)

        except Exception as e:
            if attempt == max_retries - 1:
                print(f"Error in DeepSeek R1 call after {max_retries} attempts: {e}")
                traceback.print_exc()
                return OutputSignal(
                    signal="neutral",
                    confidence=0.0,
                    reasoning=f"Error in generating analysis: {e}",
                )


def call_deepseek_portfolio(messages: list[dict], max_retries: int = 3) -> OutputSignal:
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
            # print("RAW CONTENT FROM DEEPSEEK:\n", repr(content))
            result_json = safe_parse(content)
            return PortfolioManagerOutput(**result_json)

        except Exception as e:
            if attempt == max_retries - 1:
                print(f"Error in DeepSeek R1 call after {max_retries} attempts: {e}")
                traceback.print_exc()
                return None
