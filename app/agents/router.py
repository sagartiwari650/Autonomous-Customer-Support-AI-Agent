from langchain_groq import ChatGroq

from app.config import (
    GROQ_API_KEY,
    MODEL_NAME,
)

llm = ChatGroq(
    model=MODEL_NAME,
    api_key=GROQ_API_KEY,
    temperature=0,
)


def route(message: str) -> str:

    prompt = f"""
You are a routing agent.

Classify the customer message into ONLY one category.

Categories:

support
general

Examples:

Hello
general

How are you?
general

Tell me a joke
general

I cannot login
support

Refund my payment
support

My account is locked
support

Customer Message:

{message}

Return ONLY:

general

or

support
"""

    response = llm.invoke(prompt)

    return response.content.strip().lower()