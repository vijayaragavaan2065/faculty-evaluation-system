from fastapi import FastAPI
app = FastAPI(title="Faculty Evaluation API")

@app.get("/health")
async def health():
    return {"status": "ok"}
