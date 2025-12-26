import psutil
import time
import csv
from datetime import datetime

print("Script is running!")

def collect_metrics():
    timestamp = datetime.now().isoformat()
    cpu_usage = psutil.cpu_percent(interval=1)
    memory_usage = psutil.virtual_memory().percent
    return [timestamp, cpu_usage, memory_usage]

def writeToCSV(metrics):
    with open("data/metrics.csv", mode = "a", newline = "") as file:
        writer = csv.writer(file)
        writer.writerow(metrics)

if __name__ == "__main__":
    while True:
        metrics = collect_metrics()
        writeToCSV(metrics)
        print("Logged metrics: {metrics}")
        time.sleep(5)
