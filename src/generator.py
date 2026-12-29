
import os

from dotenv import load_dotenv
import ollama
from groq import Groq

from logger_config import logger

load_dotenv()

MODEL_NAME = "llama3.2:3b"
GROQ_MODEL_NAME = "openai/gpt-oss-20b"


def get_config(name, default=None):
    """Read configuration from environment variables or Streamlit secrets."""
    value = os.getenv(name)

    if value:
        return value

    try:
        import streamlit as st
        return st.secrets.get(name, default)
    except Exception:
        return default


def generate_answer(prompt):
    provider = get_config("RAG_LLM_PROVIDER", "ollama").lower()

    try:
        if provider == "groq":
            api_key = get_config("GROQ_API_KEY")

            if not api_key:
                raise ValueError("GROQ_API_KEY is not configured.")

            logger.info(
                "Sending prompt to Groq model: %s",
                GROQ_MODEL_NAME
            )

            client = Groq(api_key=api_key)

            response = client.chat.completions.create(
                model=GROQ_MODEL_NAME,
                messages=[
                    {
                        "role": "system",
                        "content": (
                            "Answer using only the provided document context. "
                            "If the answer is not in the context, say that the "
                            "information is not available in the uploaded documents."
                        )
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=0
            )

            answer = response.choices[0].message.content

        elif provider == "ollama":
            ollama_host = get_config(
                "OLLAMA_HOST",
                "http://localhost:11434"
            )

            logger.info(
                "Sending prompt to Ollama model: %s",
                MODEL_NAME
            )

            client = ollama.Client(host=ollama_host)

            response = client.chat(
                model=MODEL_NAME,
                messages=[{"role": "user", "content": prompt}],
                options={"temperature": 0}
            )

            answer = response["message"]["content"]

        else:
            raise ValueError(
                f"Unsupported LLM provider: {provider}"
            )

        logger.info("Answer generated successfully.")
        return answer

    except Exception:
        logger.exception(
            "Answer generation failed using provider: %s",
            provider
        )
        raise
