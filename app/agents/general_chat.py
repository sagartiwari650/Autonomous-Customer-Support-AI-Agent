from langchain_groq import ChatGroq

from app.memory.postgres_memory import PostgresMemory

from app.config import (
    GROQ_API_KEY,
    MODEL_NAME,
)

llm = ChatGroq(
    model=MODEL_NAME,
    api_key=GROQ_API_KEY,
    temperature=0.4,
    streaming=True,
)


def general_chat(thread_id, message):

    history = PostgresMemory.history(thread_id)

    conversation = ""

    for _, role, text, _ in history:
        conversation += f"{role}: {text}\n"

    prompt = f"""
You are an AI Customer Support Assistant.

This is an ongoing conversation.

Conversation History:
{conversation}

Current Customer Message:
{message}

Instructions:
- Use the conversation history to answer the customer's question.
- If the answer exists in the previous conversation, use it.
- Do not claim you have no memory if the information is present in the conversation history.
- If the answer is not available in the conversation history, say so honestly.
"""

    response = llm.invoke(prompt)

    return response.content


def general_chat_stream(history):

    for chunk in llm.stream(history):

        if chunk.content:

            yield chunk.content