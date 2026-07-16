from fastapi import FastAPI

app = FastAPI(
    title="Smart MES AI Service",
    version="1.0.0"
)

@app.get("/")
def root():
    return {
        "message": "FastAPI is running successfully"
    }