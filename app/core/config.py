from dotenv import load_dotenv
from pathlib import Path

_ENV_PATH = Path(__file__).resolve().parent.parent.parent / ".env"
load_dotenv(dotenv_path=_ENV_PATH)


class ModelConfig:

    def __init__(self, name, model):
        self.name = name
        self.model = model


FAST_MODELS = [

    ModelConfig(
        "Gemini",
        "gemini/gemini-2.5-flash"
    ),

    ModelConfig(
        "Groq",
        "groq/llama-3.3-70b-versatile"
    ),

    ModelConfig(
        "Mistral",
        "mistral/mistral-small-latest"
    )

]


PRO_MODELS = [

    ModelConfig(
        "Groq",
        "groq/llama-3.3-70b-versatile"
    ),

    ModelConfig(
        "Gemini",
        "gemini/gemini-2.5-flash"
    ),

    ModelConfig(
        "Mistral",
        "mistral/mistral-small-latest"
    )

]


LOW_MODELS = [

    ModelConfig(
        "Mistral",
        "mistral/mistral-small-latest"
    ),

    ModelConfig(
        "Gemini",
        "gemini/gemini-2.5-flash"
    ),

    ModelConfig(
        "Groq",
        "groq/llama-3.3-70b-versatile"
    )

]


def get_models(mode: str):

    if not mode:
        return None

    mode_lower = mode.lower()

    if mode_lower == "fast":
        return FAST_MODELS

    elif mode_lower == "pro":
        return PRO_MODELS

    elif mode_lower == "low":
        return LOW_MODELS

    return None