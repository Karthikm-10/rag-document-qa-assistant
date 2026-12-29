
import os
import ollama

from logger_config import logger

MODEL_NAME = "llama3.2:3b"

# Uses the host machine's Ollama when running inside Docker.
OLLAMA_HOST = os.getenv(
    "OLLAMA_HOST",
    "http://localhost:11434"
)

ollama_client = ollama.Client(host=OLLAMA_HOST)


def generate_answer(prompt):
    """Generate an answer using the local Ollama model."""

    try:
        logger.info("Sending prompt to Ollama model: %s", MODEL_NAME)

        response = ollama_client.chat(
            model=MODEL_NAME,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            options={"temperature": 0}
        )

        answer = response["message"]["content"]

        logger.info("Answer generated successfully.")
        return answer

    except ollama.ResponseError:
        logger.exception(
            "Ollama model error. Check that %s is installed.",
            MODEL_NAME
        )
        raise

    except Exception:
        logger.exception(
            "Could not connect to Ollama at %s.",
            OLLAMA_HOST
        )
        raise
