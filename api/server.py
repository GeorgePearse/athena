"""Main FastAPI server for model hosting."""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Any, Dict

app = FastAPI(
    title="Model Hosting API",
    description="Efficient and simple model hosting system",
    version="0.1.0",
)


class PredictionRequest(BaseModel):
    """Request body for model inference."""

    model_id: str
    input: Dict[str, Any]


class PredictionResponse(BaseModel):
    """Response body for model inference."""

    model_id: str
    prediction: Dict[str, Any]
    duration_ms: float


@app.get("/health")
async def health_check() -> Dict[str, str]:
    """Health check endpoint."""
    return {"status": "healthy"}


@app.get("/models")
async def list_models() -> Dict[str, Any]:
    """List available models."""
    return {"models": []}


@app.post("/predict")
async def predict(request: PredictionRequest) -> PredictionResponse:
    """Run inference on a model."""
    raise HTTPException(status_code=501, detail="Not implemented yet")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
