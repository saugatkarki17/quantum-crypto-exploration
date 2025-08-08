# Explanation of Anomaly Detection Code

This Python script simulates network traffic data, detects anomalies using the Isolation Forest algorithm, and visualizes the results. It’s designed to be simple for a student research project.

## Overview
The code does three things:
1. **Simulates Data**: Creates a dataset with normal and unusual network traffic (packet size and timing interval).
2. **Detects Anomalies**: Uses Isolation Forest to find unusual data points.
3. **Visualizes Results**: Plots normal points in blue and anomalies in red, saving the plot as an image.

## Code Breakdown
The script uses libraries like `pandas` for data handling, `matplotlib` for plotting, and `sklearn` for the Isolation Forest algorithm.

### 1. Simulating Data
The `simulate_data` function creates:
- **Normal data**: Packet sizes (~150 bytes) and timing intervals (~10 ms) for typical traffic.
- **Anomaly data**: Larger packet sizes (e.g., 1500 bytes) or irregular timing (e.g., 1 or 50 ms).
- Combines them into a single table (DataFrame).

### 2. Detecting Anomalies
The `detect_anomalies` function:
- Uses **Isolation Forest**, a machine learning algorithm that isolates unusual points.
- Assumes 20% of data might be anomalies (`contamination=0.2`).
- Adds:
  - `is_anomaly`: Labels points as normal (1) or anomalous (-1).
  - `score`: Confidence score (lower means more likely an anomaly).

### 3. Visualizing Results
The `visualize` function:
- Creates a `results` folder.
- Makes a scatter plot:
  - **X-axis**: Packet size (bytes).
  - **Y-axis**: Timing interval (ms).
  - **Colors**: Blue for normal, red for anomalies.
- Saves the plot as `anomaly_plot.png` and displays it.

### 4. Main Execution
The script:
1. Generates simulated data.
2. Detects anomalies.
3. Prints the DataFrame with labels and scores.
4. Creates and saves the plot.

## Output
- A table shows packet sizes, timing intervals, anomaly labels, and scores.
- A scatter plot is saved in the `results` folder, with normal points (blue) and anomalies (red).

## Why It Matters
This code shows how to detect unusual network traffic, useful for spotting security issues like cyberattacks. Isolation Forest is great for small datasets and doesn’t need labeled data, making it perfect for student projects.

## How to Use
1. Install Python and libraries (`pandas`, `matplotlib`, `scikit-learn`).
2. Run the script.
3. Check the `results` folder for `anomaly_plot.png` and view the printed table.