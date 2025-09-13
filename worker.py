# worker.py
import asyncio
import aiohttp
import time
import concurrent.futures

ORCHESTRATOR_URL = "http://localhost:8001/process"

async def send_to_orchestrator(sample, session):
    try:
        async with session.post(ORCHESTRATOR_URL, json={"sample": sample}) as resp:
            resp.raise_for_status()
            data = await resp.json()
            print(f"Processed sample '{sample}': {data}")
            return data
    except Exception as e:
        print(f"Error processing sample '{sample}': {e}")
        return None

async def main(samples=None):

    async with aiohttp.ClientSession() as session:
        tasks = [send_to_orchestrator(sample, session) for sample in samples]
        results = await asyncio.gather(*tasks, return_exceptions=True)

    return results

def run_async_worker(worker_samples):
    asyncio.run(main(worker_samples))

if __name__ == "__main__":

    start_time = time.time()

    samples = [f"sample_{i}" for i in range(1000)]


    with concurrent.futures.ProcessPoolExecutor(max_workers=4) as executor:
        futures = [executor.submit(run_async_worker, samples[i::4]) for i in range(4)]
        for future in concurrent.futures.as_completed(futures):
            try:
                future.result()
            except Exception as e:
                print(f"Worker encountered an error: {e}")


    print("All samples processed.")
    print(f"Total processing time: {time.time() - start_time} seconds")