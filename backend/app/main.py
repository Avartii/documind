from fastapi import FastAPI
from pydantic import BaseModel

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