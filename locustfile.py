import json, os, random, time
from locust import HttpUser, task, between, constant

SSE = os.getenv("VARIANT") == "sse"

class Student(HttpUser):
    wait_time = constant(1) if SSE else between(1.8, 2.2)

    def on_start(self):
        self.order, self.last = random.randrange(50), None

    def seen(self, data):
        if self.last and data["changed_at"] != self.last:
            ms = (time.time() - data["changed_at"]) * 1000
            self.environment.stats.log_request("STALE", "staleness", ms, 0)
        self.last = data["changed_at"]

    @task
    def watch(self):
        if not SSE:
            r = self.client.get(f"/status/{self.order}", name="/status")
            if r.ok:
                self.seen(r.json())
            return
        end = time.time() + 30  # hold one stream, then reconnect
        with self.client.get(f"/stream/{self.order}", name="/stream", stream=True, timeout=120,
                             catch_response=True) as r:
            for line in r.iter_lines():
                if line.startswith(b"data:"):
                    self.seen(json.loads(line[5:]))
                if time.time() > end:
                    break
            r.success()
            r.close()
