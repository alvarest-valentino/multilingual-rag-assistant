from fastapi import FastAPI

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