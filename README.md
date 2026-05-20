# Manufacturing Data Pipeline & Anomaly Detection Framework

A modular, object-oriented Python software framework designed for high-throughput industrial telemetry ingestion, unique data filtering, and automated 3-Sigma statistical outlier detection. 

The system processes raw factory data, isolates operational metrics for specific machinery, and provides a comprehensive visual analytics suite (including static control charts and dynamic 3D temporal animations) to diagnose localized machine tool wear before catastrophic failure occurs.

---

## 🚀 Key Features

* **Optimized Data Preprocessing:** Leverages Pandas and NumPy vectorization instead of slow looping, enabling fast typical time complexity lookups via containment masking.
* **Memory-Safe Partitioning:** Utilizes strict decoupling methods (`.copy()`) to prevent memory fragmentation and keep execution lightweight on edge gateways.
* **Automated Anomaly Engine:** Implements a strict mathematical 3-Sigma boundary rule to calculate dynamic process ceilings.
* **Advanced Visual Analytics:** Generates static diagnostic charts (Process Control, Variance Histogram, Correlation Heatmap) and interactive 3D time-series scatter animations using Plotly.

---

## 🛠️ Project Structure

```text
├── data/
│   └── telemetry_log.csv     # Raw input dataset (100k rows)
├── src/
│   ├── __init__.py
│   ├── pipeline.py           # Core OOP ManufacturingFramework class
│   └── visualization.py      # Script generating plots and 3D animations
├── output/
│   ├── static_control_chart.png
│   ├── static_distribution_histogram.png
│   ├── static_correlation_heatmap.png
│   └── dynamic_3d_animation.html
├── requirements.txt          # Third-party library dependencies
└── README.md                 # Project documentation