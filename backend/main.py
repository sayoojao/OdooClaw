from fastapi import FastAPI

app = FastAPI(title="OdooClaw", version="0.1.0")

@app.get("/")
async def root():
    return {"message": "Welcome to OdooClaw API"}

@app.get("/health")
async def health_check():
    return {"status": "ok"}
