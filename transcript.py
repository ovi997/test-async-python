from fastapi import FastAPI, Request
import asyncio


app = FastAPI()


@app.post("/stt")
async def stt(request: Request):
    data = await request.json()
    print(f"STT received data: {data}")
    await asyncio.sleep(5)  # Simulate processing delay

    return True
