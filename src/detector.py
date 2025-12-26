import pandas as pd

file_path = "data/metrics.csv"

def detect_anomalies(file_path):
    data = pd.read_csv(file_path)

    cpu_mean = data['cpu_percent'].mean()
    cpu_std = data['cpu_percent'].std()

    memory_mean = data['memory_percent'].mean()
    memory_std = data['memory_percent'].std()
    cpu_threshold = cpu_mean + (2 * cpu_std)
    memory_threshold = memory_mean + (2 * memory_std)

    anomalies = data[
        (data['cpu_percent'] > cpu_threshold) |
        (data['memory_percent'] > memory_threshold)
    ]

    return anomalies

if __name__ == "__main__":
    anomalies = detect_anomalies("data/metrics.csv")


    if anomalies.empty:
        print("✅ No anomalies detected.")
    else:
        print("🚨 Anomalies detected:")
        print(anomalies)