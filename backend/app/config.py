import os
from dotenv import load_dotenv

# Read the .env file and make its values available through os.getenv().
load_dotenv()


def _require(name: str) -> str:
    """Get a setting, or stop immediately with a clear message if it's missing."""
    value = os.getenv(name)
    if not value or value in ("not-set-yet", "your-key-here"):
        raise RuntimeError(
            f"Missing setting '{name}'. Add it to backend/.env (see .env.example)."
        )
    return value


LLM_API_KEY = _require("LLM_API_KEY")
LLM_MODEL = _require("LLM_MODEL")
# Optional: if blank, the OpenAI library uses OpenAI's own servers.
LLM_BASE_URL = os.getenv("LLM_BASE_URL") or None