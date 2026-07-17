from fastapi import FastAPI

app = FastAPI(
    title="Poovi API",
    version="0.0.1-alpha"
)

@app.get("/")
def root():
    return {
        "message": "Welcome to Poovi API 🌸"
    }

@app.get("/api/v1/health")
def health():
    return {
        "status": "healthy",
        "service": "Poovi API",
        "version": "0.0.1-alpha"
    }