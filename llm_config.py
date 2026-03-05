import os
from pathlib import Path

from dotenv import load_dotenv
from crewai import LLM

load_dotenv(dotenv_path=Path(__file__).with_name(".env"), override=True)


def _required_env(name: str) -> str:
    value = (os.getenv(name) or "").strip()
    if not value:
        raise ValueError(f"{name} is missing. Set it in .env before running the app.")
    return value


llm = LLM(
    model=_required_env("MODEL_NAME"),
    base_url=_required_env("OPENAI_BASE_URL"),
    api_key=_required_env("OPENAI_API_KEY"),
)
