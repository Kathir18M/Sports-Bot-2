from fastapi import APIRouter
from fastapi.responses import StreamingResponse

from app.ai.llm import (
    generate_response,
    stream_response
)

from app.rag.startup import rag_pipeline
from app.prompts.rag_prompt import build_prompt

router = APIRouter()


@router.get("/chat")
def chat(q: str, mode: str):

    
    results = rag_pipeline.retriever.retrieve(q)

    
    context = rag_pipeline.retriever.build_context(results)


    prompt = build_prompt(context, q)

    return generate_response(prompt, mode)


@router.get("/chat/stream")
def chat_stream(q: str, mode: str):

    
    results = rag_pipeline.retriever.retrieve(q)


    context = rag_pipeline.retriever.build_context(results)

    
    prompt = build_prompt(context, q)


    return StreamingResponse(
        stream_response(prompt, mode),
        media_type="text/plain"
    )