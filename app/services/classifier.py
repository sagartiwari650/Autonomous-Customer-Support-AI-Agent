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


def classify(message: str):

    prompt = f"""
You are a customer support classifier.

Classify the ticket.

Return ONLY valid JSON.

Example:

{{
    "issue_type":"Login",
    "sentiment":"Negative"
}}

Issue Types:

- Login
- Payment
- Billing
- Refund
- Technical
- General

Sentiment:

- Positive
- Neutral
- Negative

Customer Message:

{message}
"""

    response = llm.invoke(prompt)

    return response.content