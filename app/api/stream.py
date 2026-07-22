from fastapi import APIRouter
from fastapi.responses import StreamingResponse

from app.agents.general_chat import general_chat_stream

router = APIRouter(
    prefix="/stream",
    tags=["Streaming"]
)


@router.post("/chat")
async def stream_chat():

    history = [

        ("human", "Hello")

    ]

    async def generator():

        for token in general_chat_stream(history):

            yield token

    return StreamingResponse(
        generator(),
        media_type="text/plain"
    )