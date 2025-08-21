from fastapi import FastAPI
from dotenv import load_dotenv

# Load variables from .env if present
load_dotenv()

from app.routers import ingest

app = FastAPI(title="Proo - Autonomous AI Worker (Week 1 POC)")

# Register routers
app.include_router(ingest.router, prefix="/api", tags=["ingest"])

@app.get("/")
def read_root():
    return {"message": "Hello, World! 🚀 Proo backend is running"}
