from fastapi import FastAPI

app = FastAPI(
    title="Animatronic Backend",
    description="Local backend for speech, AI, audio, and servo control",
    version="0.1.0"
)

@app.get("/")
def root():
    return {"status": "ok", "message": "Animatronic backend running"}
