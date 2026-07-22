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


class Reply(BaseModel):
    subject: str
    body: str


structured_llm = llm.with_structured_output(Reply)


def generate_reply(

    customer_name: str,

    customer_message: str,

    issue_type: str,

    sentiment: str,

    image_description: str = "",

    context: str = "",

    history: str = "",

):

    prompt = f"""
You are an AI Customer Support Agent.

Customer Information:
- Name: {customer_name}

Conversation History:
{history if history else "No previous conversation."}

Current Customer Message:
{customer_message}

Uploaded Image Analysis:
{image_description if image_description else "No image was uploaded."}

Issue Type:
{issue_type}

Customer Sentiment:
{sentiment}

Knowledge Base:
{context}

Instructions:

- This is an ongoing conversation with the customer.
- Use the conversation history to maintain context.
- The customer information above is authoritative.
- If the customer asks for their name, use the customer information.
- If the customer refers to something mentioned earlier, use the conversation history.
- Use both the customer's message and the image analysis.
- If the image shows product damage, mention it.
- If the image contains readable text (receipt, error message, invoice), use that information.
- Do not invent details that are not visible.
- If no image was uploaded, ignore the image section.
- Use the knowledge base when relevant.
- Respond politely and professionally.

Return:
1. Subject
2. Email Reply
"""

    return structured_llm.invoke(prompt)