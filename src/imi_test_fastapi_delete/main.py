from fastapi import FastAPI

app = FastAPI(title="iMi-test-fastapi-delete")

@app.get("/")
async def root():
    return {"message": "Hello from iMi-test-fastapi-delete"}

@app.get("/health")
async def health():
    return {"status": "healthy"}
