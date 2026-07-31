"""Groq-backed CrewAI language model configuration."""

import os
from crewai import LLM
from dotenv import load_dotenv


def get_groq_llm() -> LLM:
    """Return the configured Groq Llama model or raise a clear configuration error."""
    load_dotenv()
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise RuntimeError("GROQ_API_KEY is missing. Copy .env.example to .env and add your Groq API key.")
    return LLM(model="groq/llama-3.3-70b-versatile", api_key=api_key, temperature=0.3)
