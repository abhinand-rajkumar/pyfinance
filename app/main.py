from fastapi import FastAPI

app = FastAPI(
    title="PyFinance API",
    description="Personal finance management application",
    version="0.1.0",
)

@app.get("/")
def home():
    return {
        "message" : "Welcome to PyFinance"
    }

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }
