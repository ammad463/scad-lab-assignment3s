import os
from locust import HttpUser, task, between

PATH = os.getenv("VARIANT", "/v1/bookings")

class Student(HttpUser):
    wait_time = between(1, 3)

    @task
    def book(self):
        self.client.post(PATH)
