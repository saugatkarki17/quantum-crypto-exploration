import os
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.ensemble import IsolationForest

def simulate_data():
    normal = pd.DataFrame({
        'packet_size': [150, 160, 155, 145, 152],
        'timing_interval': [10, 11, 12, 9, 10]
    })
    anomaly = pd.DataFrame({
        'packet_size': [1500, 1400, 1350, 1600, 155],
        'timing_interval': [2, 1, 50, 2, 3]
    })
    df = pd.concat([normal, anomaly], ignore_index=True)
    return df

def detect_anomalies(df):
    model = IsolationForest(contamination=0.2, random_state=42)
    model.fit(df[['packet_size', 'timing_interval']])
    df['is_anomaly'] = model.predict(df[['packet_size', 'timing_interval']])
    df['score'] = model.decision_function(df[['packet_size', 'timing_interval']])
    return df

def visualize(df):
    os.makedirs("results", exist_ok=True)
    plt.figure(figsize=(8, 6))
    colors = df['is_anomaly'].map({1: 'blue', -1: 'red'})
    plt.scatter(df['packet_size'], df['timing_interval'], c=colors)
    plt.title("Isolation Forest - Anomaly Detection")
    plt.xlabel("Packet Size (bytes)")
    plt.ylabel("Timing Interval (ms)")
    plt.grid(True)
    plt.savefig("results/anomaly_plot.png")
    plt.show()
    print("Anomaly plot saved to results/anomaly_plot.png")

if __name__ == "__main__":
    df = simulate_data()
    df = detect_anomalies(df)
    print(df)
    visualize(df)
