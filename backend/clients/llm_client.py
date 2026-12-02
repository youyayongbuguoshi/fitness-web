from langchain_core.language_models.chat_models import BaseChatModel
from langchain_openai import ChatOpenAI

from core.config import Settings


def create_llm(settings: Settings) -> BaseChatModel | None:
    if not settings.openai_api_key_value:
        return None
    return ChatOpenAI(
        model=settings.openai_model,
        api_key=settings.openai_api_key_value,
        base_url=settings.openai_base_url or None,
        temperature=settings.llm_temperature,
        timeout=settings.llm_timeout_seconds,
        max_retries=1,
    )
