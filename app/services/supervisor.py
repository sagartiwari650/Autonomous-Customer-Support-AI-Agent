from enum import Enum

from pydantic import BaseModel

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


class Decision(str, Enum):
    AUTO_APPROVE = "AUTO_APPROVE"
    HUMAN_APPROVAL = "HUMAN_APPROVAL"


class SupervisorOutput(BaseModel):

    decision: Decision

    priority: str

    reason: str


structured_llm = llm.with_structured_output(
    SupervisorOutput
)


def supervise(

    customer_message: str,

    ai_reply: str,

):

    prompt = f"""
You are a Senior Customer Support Supervisor.

Your job is to decide whether an AI generated reply
can be sent automatically.

Return:

decision
priority
reason

AUTO_APPROVE if

- Login
- Password Reset
- FAQ
- Greeting
- Basic Technical Issue

HUMAN_APPROVAL if

- Refund
- Billing
- Payment
- Legal
- Threat
- Abusive Language
- VIP Customer
- Account Deletion
- Security Issue

Customer Message:

{customer_message}

AI Reply:

{ai_reply}
"""

    return structured_llm.invoke(prompt)