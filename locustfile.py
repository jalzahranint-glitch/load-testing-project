from locust import HttpUser, task, between
import time
import random
import os

class PerformanceUser(HttpUser):
    wait_time = between(1, 3)
    host = "https://jsonplaceholder.typicode.com"

    @task(3)
    def data_processing(self):
        start = time.time()
        data = [random.randint(1, 1000000) for _ in range(100000)]
        sorted(data)
        elapsed = (time.time() - start) * 1000
        self.environment.events.request.fire(
            request_type="TASK",
            name="Data Processing",
            response_time=elapsed,
            response_length=0,
            exception=None,
        )

    @task(2)
    def database_query(self):
        time.sleep(0.5)
        self.environment.events.request.fire(
            request_type="TASK",
            name="Database Query",
            response_time=500,
            response_length=0,
            exception=None,
        )

    @task(2)
    def api_request(self):
        self.client.get("/posts")

    @task(1)
    def file_io(self):
        start = time.time()
        filename = f"test_{os.getpid()}_{random.randint(0,99999)}.txt"
        with open(filename, "w") as f:
            f.write("Load testing simulation. " * 10000)
        with open(filename, "r") as f:
            f.read()
        os.remove(filename)
        elapsed = (time.time() - start) * 1000
        self.environment.events.request.fire(
            request_type="TASK",
            name="File IO",
            response_time=elapsed,
            response_length=0,
            exception=None,
        )

    @task(3)
    def computation_task(self):
        start = time.time()
        sum(x ** 2 for x in range(10000))
        elapsed = (time.time() - start) * 1000
        self.environment.events.request.fire(
            request_type="TASK",
            name="Computation Task",
            response_time=elapsed,
            response_length=0,
            exception=None,
        )

    @task(1)
    def logging_task(self):
        with open("log.txt", "a") as f:
            f.write(f"Task at {time.strftime('%Y-%m-%d %H:%M:%S')}\n")
        self.environment.events.request.fire(
            request_type="TASK",
            name="Logging Task",
            response_time=1,
            response_length=0,
            exception=None,
        )