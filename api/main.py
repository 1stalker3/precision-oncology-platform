"""FastAPI application entry point."""

from fastapi import FastAPI

app = FastAPI(
    title="Precision Oncology Platform",
    description=(
        "Research and clinical decision-support platform for precision oncology."
    ),
    version="0.1.0",
)


@app.get("/health", tags=["System"])
async def health_check() -> dict[str, str]:
    """Return application health status."""
    return {"status": "ok"}
