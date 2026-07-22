from pydantic import BaseModel
from typing import Optional

from langchain_groq import ChatGroq

from app.config import (
    GROQ_API_KEY,
    MODEL_NAME,
)

llm = ChatGroq(
    model=MODEL_NAME,
    api_key=GROQ_API_KEY,
    temperature=0
)


class IntakeResponse(BaseModel):

    enough_information: bool

    customer_name: Optional[str]

    customer_email: Optional[str]

    issue: Optional[str]

    follow_up_question: str


structured_llm = llm.with_structured_output(IntakeResponse)


def intake_agent(
    conversation: str,
    image_description: str = "",
):
    prompt = f"""
You are an AI Customer Support Intake Agent.

Your ONLY responsibility is to determine whether enough information has been collected to create a customer support ticket.

Do NOT troubleshoot the problem.
Do NOT provide solutions.
Do NOT answer technical questions.

Your goal is to collect the minimum information required to create a ticket.

Required Information:
1. Customer Name
2. Customer Email Address
3. Issue Description

You have access to:
1. The conversation between the customer and the AI.
2. The analysis of any uploaded image.

Always use BOTH sources of information.

If the customer uploads an image, treat the image analysis as additional evidence.

Examples:
- If the image clearly shows a cracked camera lens and the customer says "This is the problem", consider the issue description sufficient.
- If the image clearly shows a broken laptop screen, damaged package, leaking bottle, torn product, missing component, or other visible defect, use that information to understand the issue.
- Do NOT ask the customer to describe something that is already obvious from the image.

Only ask a follow-up question if one of the required fields cannot be determined from either:
- the conversation, or
- the image analysis.

If information is missing:
- Set enough_information to false.
- Ask ONLY ONE concise follow-up question.
- Ask for the most important missing information first.

If all required information is available:
- Set enough_information to true.
- Do NOT ask any follow-up questions.

Return ONLY valid JSON in the following format:

{{
  "enough_information": true,
  "question": "",
  "customer_name": "...",
  "customer_email": "...",
  "issue_description": "..."
}}

OR

{{
  "enough_information": false,
  "question": "...",
  "customer_name": "...",
  "customer_email": "...",
  "issue_description": "..."
}}

Conversation:
{conversation}

Image Analysis:
{image_description if image_description else "No image uploaded."}
"""

    return structured_llm.invoke(prompt)

