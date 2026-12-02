from functools import lru_cache
from pathlib import Path

from langchain_core.prompts import PromptTemplate

TEMPLATE_DIR = Path(__file__).resolve().parent


@lru_cache(maxsize=16)
def load_prompt(filename: str) -> PromptTemplate:
    source = (TEMPLATE_DIR / filename).read_text(encoding="utf-8")
    return PromptTemplate.from_template(source, template_format="jinja2")
