import os

from langchain_openai import ChatOpenAI
from openai import OpenAI

from document_analyzer.configuration import get_configuration


async def init_azure_chat() -> ChatOpenAI:
    configuration = get_configuration("azure")

    return ChatOpenAI(
        base_url=configuration["openai_api_base"],
        model=configuration["deployment_name"],
        api_key=os.environ["OPENAI_API_KEY"],
        temperature=0,
        store=True
    )

def init_open_ai_client() -> OpenAI:
    configuration = get_configuration("azure")

    return OpenAI(
        base_url=configuration["openai_api_base"],
        api_key=os.environ["OPENAI_API_KEY"]
    )