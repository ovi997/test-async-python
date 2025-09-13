from fastapi import FastAPI, Request
import time
import asyncio

app = FastAPI()

@app.post("/translate")
async def translate(request: Request):
    data = await request.json()
    print(f"Translate received data: {data}")
    await asyncio.sleep(5)  # Simulate processing delay

    return True