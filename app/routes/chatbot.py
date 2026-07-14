from fastapi import APIRouter
from fastapi.responses import StreamingResponse


from app.ai.llm import (

    generate_response,

    stream_response

)

router = APIRouter()


@router.get("/chat")
def chat(q: str, mode: str):

    return generate_response(q, mode)


@router.get("/chat/stream")
def chat_stream(q: str, mode: str):

    return StreamingResponse(

        stream_response(q, mode),

        media_type="text/plain"

    )