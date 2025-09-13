# orchestrator_fastapi.py
from fastapi import FastAPI, Request
import aiohttp

app = FastAPI()
session: aiohttp.ClientSession = None  # Global session

@app.on_event("startup")
async def startup_event():
    global session
    session = aiohttp.ClientSession()

@app.on_event("shutdown")
async def shutdown_event():
    await session.close()

@app.post("/process")
async def process(request: Request):
    data = await request.json()
    
    # Call API 1
    async with session.post("http://localhost:9001/stt", json=data, timeout=3000) as resp1:
        resp1.raise_for_status()
        data1 = await resp1.json()

    # Use result from API 1 to call API 2
    print(data1)

    async with session.post("http://127.0.0.1:7001/translate", json=data1, timeout=3000) as resp2:
        resp2.raise_for_status()
        data2 = await resp2.json()

    print(data2)

    return True
