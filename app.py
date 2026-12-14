import asyncio, json, random, time
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.responses import StreamingResponse

STATES = ["received", "cooking", "ready"]
orders = {i: (0, time.time()) for i in range(50)}

async def simulator():
    while True:
        await asyncio.sleep(0.2)  # each order changes about every 10 s
        i = random.randrange(50)
        orders[i] = ((orders[i][0] + 1) % 3, time.time())

@asynccontextmanager
async def lifespan(app):
    task = asyncio.create_task(simulator())
    yield
    task.cancel()

app = FastAPI(lifespan=lifespan)

def view(i):
    state, changed = orders[i]
    return {"order": i, "status": STATES[state], "changed_at": changed}

@app.get("/status/{i}")
async def status(i: int):
    return view(i % 50)

@app.get("/stream/{i}")
async def stream(i: int):
    async def events():
        last = None
        while True:
            now = view(i % 50)
            if now["changed_at"] != last:
                last = now["changed_at"]
                yield f"data: {json.dumps(now)}\n\n"
            await asyncio.sleep(0.1)
    return StreamingResponse(events(), media_type="text/event-stream")
