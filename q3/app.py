import queue, threading, time, uuid
from fastapi import FastAPI

app = FastAPI()
jobs: queue.Queue = queue.Queue()
done = 0

def confirm(booking_id):
    time.sleep(0.3)  # slow external confirmation

def worker():
    global done
    while True:
        confirm(jobs.get())
        done += 1
        jobs.task_done()

threading.Thread(target=worker, daemon=True).start()

@app.post("/v1/bookings")
def book_sync():
    confirm(str(uuid.uuid4()))
    return {"status": "confirmed"}

@app.post("/v2/bookings")
def book_queued():
    booking_id = str(uuid.uuid4())
    jobs.put(booking_id)
    return {"status": "received", "id": booking_id}

@app.get("/stats")
def stats():
    return {"confirmed_by_worker": done, "waiting_in_queue": jobs.qsize()}
