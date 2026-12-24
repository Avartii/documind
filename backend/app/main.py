from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

# Create the app. The title and version appear on the automatic docs page.
app = FastAPI(title="docuMind API", version="0.1.0")


# ---------- Data shapes (Pydantic models) ----------

class EchoRequest(BaseModel):
    """What the frontend must send to /echo."""
    message: str


class EchoResponse(BaseModel):
    """What /echo sends back."""
    reply: str
    length: int


class AskRequest(BaseModel):
    """What the frontend must send to /ask."""
    question: str = Field(min_length=1, max_length=2000)


class AskResponse(BaseModel):
    """The model's answer, with usage numbers for tracking cost and speed."""
    answer: str
    model: str
    input_tokens: int | None
    output_tokens: int | None
    seconds: float


# ---------- Endpoints ----------

@app.get("/")
def root():
    return {"message": "docuMind API is running"}


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/echo", response_model=EchoResponse)
def echo(request: EchoRequest):
    return EchoResponse(
        reply=f"You said: {request.message}",
        length=len(request.message),
    )


@app.post("/ask", response_model=AskResponse)
def ask(request: AskRequest):
    # Imported here so /health still works before the API key is set.
    try:
        from app.llm import LLMError, ask_llm
    except RuntimeError as e:  # a setting is missing
        raise HTTPException(status_code=503, detail=str(e)) from e

    try:
        return ask_llm(request.question)
    except LLMError as e:
        raise HTTPException(status_code=502, detail=str(e)) from e
