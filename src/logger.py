import time

class EventLogger:

    def __init__(self):
        self.logs = []

    def log(self, event):
        timestamp = time.strftime("%H:%M:%S")
        self.logs.append(f"{timestamp} - {event}")
        print(f"{timestamp} - {event}")

    def get_logs(self):
        return self.logs