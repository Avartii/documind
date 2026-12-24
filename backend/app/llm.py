import time

from openai import (
    OpenAI,
    APIConnectionError,
    APIStatusError,
    APITimeoutError,
    AuthenticationError,
    RateLimitError,
)

from app import config

# Create ONE client when this file is first loaded, and reuse it for every request.
client = OpenAI(
    api_key=config.LLM_API_KEY,
    base_url=config.LLM_BASE_URL,
    timeout=30.0,     # give up if no reply within 30 seconds
    max_retries=2,    # automatically retry temporary failures twice
)

SYSTEM_PROMPT = (
    "You are a helpful, concise assistant. "
    "If you don't know something, say so instead of guessing."
)


class LLMError(Exception):
    """Our own error type, so the rest of the app never deals with library-specific errors."""


def ask_llm(question: str) -> dict:
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": question},
    ]

    start = time.perf_counter()
    try:
        response = client.chat.completions.create(
            model=config.LLM_MODEL,
            messages=messages,
        )
    except AuthenticationError as e:
        raise LLMError("The API key was rejected. Check LLM_API_KEY in .env.") from e
    except RateLimitError as e:
        raise LLMError("Rate limit hit (too many requests). Wait a minute and try again.") from e
    except (APIConnectionError, APITimeoutError) as e:
        raise LLMError("Could not reach the AI service (network problem or timeout).") from e
    except APIStatusError as e:
        raise LLMError(f"The AI service returned error {e.status_code}: {e.message}") from e
    seconds = time.perf_counter() - start

    usage = response.usage
    return {
        "answer": response.choices[0].message.content or "",
        "model": response.model,
        "input_tokens": usage.prompt_tokens if usage else None,
        "output_tokens": usage.completion_tokens if usage else None,
        "seconds": round(seconds, 2),
    }