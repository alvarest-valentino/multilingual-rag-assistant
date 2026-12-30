from fastapi import FastAPI
from app.schemas import ChatRequest, ChatResponse

app = FastAPI(title="Multilingual Knowledge Assistant",
              version="0.1.0",
              description="A multilingual knowledge assistant that can answer questions based on a given context.")


@app.get("/health")
def health_check() -> dict[str, str]:
    """Get the health status of the application."""
    return {
        "status": "ok",
        "version": app.version,
    }
    
    
@app.post("/chat")
def chat_endpoint(request: ChatRequest) -> ChatResponse:
    """Handle chat requests and return answers (not implemented yet)."""
    return ChatResponse(
        answer="Retrieval is not implemented yet.",
        answer_language=request.answer_language,
        sources=[]
    )