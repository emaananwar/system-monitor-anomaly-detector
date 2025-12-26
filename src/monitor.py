import psutil
import time
import csv
import os
from datetime import datetime

file_path = "data/metrics.csv"

print("Script is running!")

def collect_metrics():
    timestamp = datetime.now().isoformat()
    cpu_usage = psutil.cpu_percent(interval=1)
    memory_usage = psutil.virtual_memory().percent
    return [timestamp, cpu_usage, memory_usage]

def writeToCSV(metrics):
    file_exists = os.path.isfile(file_path)

    with open(file_path, mode = "a", newline = "") as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow(["timestamp", "cpu_percent", "memory_percent"])
            
        writer.writerow(metrics)

if __name__ == "__main__":
    while True:
        metrics = collect_metrics()
        writeToCSV(metrics)
        print("Logged metrics: {metrics}")
        time.sleep(5)
