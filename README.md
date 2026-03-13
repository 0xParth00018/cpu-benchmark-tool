# 🖥 CPU Benchmark and System Monitoring Tool

A **Python-based CPU benchmarking and system monitoring application** built with Flask.
This tool evaluates **single-core and multi-core CPU performance** and displays **real-time hardware statistics** on an interactive dashboard.

---

## 🚀 Features

* 🔐 User Login & Registration System
* ⚡ Single-Core CPU Benchmark Test
* 🚀 Multi-Core Benchmark using Multiprocessing
* 💻 Real-Time CPU Hardware Information
* 📊 Live CPU Usage Graph
* 🗂 Benchmark History Storage
* 📈 Interactive Dashboard UI

---

## 🧰 Technologies Used

| Technology      | Purpose                    |
| --------------- | -------------------------- |
| Python          | Core programming language  |
| Flask           | Backend web framework      |
| SQLAlchemy      | Database ORM               |
| SQLite          | Local database storage     |
| psutil          | System hardware monitoring |
| multiprocessing | Multi-core benchmarking    |
| Bootstrap       | Frontend styling           |
| Chart.js        | Real-time graphs           |

---

## 🏗 System Architecture

User → Frontend Dashboard → Flask Backend → Benchmark Engine → Database → Results Display

---

## ⚙ Installation

Clone the repository:

```bash
git clone https://github.com/0xParth00018/cpu-benchmark-tool.git
```

Go to the project directory:

```bash
cd cpu-benchmark-tool
```

Install required dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python app.py
```

Open in browser:

```
http://127.0.0.1:5000
```

---

## 📊 Benchmark Methodology

The benchmark runs CPU-intensive mathematical operations and measures execution time.

Performance Score Formula:

```
Score = Total Operations / Time Taken
```

The system performs:

* **Single-Core Test** → Measures performance of a single CPU thread
* **Multi-Core Test** → Measures parallel processing capability using multiprocessing

---

## 📷 Screenshots

(Add screenshots here)

Example sections:

* Login Page
* Dashboard
* CPU Hardware Information
* Live CPU Graph
* Benchmark Results Table

---

## 🎯 Future Improvements

* GPU Benchmark Support
* Memory Benchmark
* Cross-System Performance Comparison
* Leaderboard for Benchmark Scores
* Cloud Deployment Support

---

## 👨‍💻 Author

**Parth**
GitHub: https://github.com/0xParth00018

---

## ⭐ If you like this project

Give it a **star ⭐ on GitHub**!
