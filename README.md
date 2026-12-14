# 🚀 API Performance Monitor

A Python-based API monitoring application designed to track API availability, response times, HTTP status codes and performance metrics through a dashboard interface.

## 📌 Project Overview

API Performance Monitor is a lightweight monitoring system that helps users understand the performance and reliability of APIs.

It collects API response information, stores monitoring data in an SQLite database and presents the results through a web-based dashboard.

The project provides a simple way to observe API performance and identify slow or unsuccessful responses.

## ✨ Features

- **API Status Monitoring:** Tracks API availability and status codes.
- **Response Time Tracking:** Measures how long an API takes to respond.
- **Performance Analytics:** Displays collected API performance information.
- **SQLite Database:** Stores monitoring records for future analysis.
- **Dashboard Interface:** Presents monitoring information in an organized format.
- **Fastest & Slowest Response:** Helps identify performance differences between monitored APIs.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| Flask | Backend web framework |
| Requests | Sending HTTP requests |
| SQLite | Database management |
| HTML | Dashboard structure |
| CSS | Dashboard styling |

## 📂 Project Structure

```text
api-performance-monitor/
│
├── templates/
│   └── Dashboard HTML files
│
├── app.py
├── monitor.db
├── requirements.txt
└── README.md
```

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/howrang23/api-performance-monitor.git
```

### 2. Navigate to the project directory

```bash
cd api-performance-monitor
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
python app.py
```

### 5. Open the application

Visit:

```text
http://127.0.0.1:5000
```

## 📊 How It Works

1. The application sends HTTP requests to the APIs being monitored.
2. It collects response times and HTTP status codes.
3. Monitoring information is stored in SQLite.
4. The dashboard displays the collected performance information.
5. Users can examine API availability and response performance.

## 🎯 Project Objectives

- Understand API monitoring concepts.
- Learn how HTTP requests and responses work.
- Measure API response performance.
- Store monitoring information using SQLite.
- Develop a web-based monitoring dashboard.

## 🔮 Future Enhancements

- Real-time monitoring updates.
- Graphical performance visualizations.
- Automated alerts for API failures.
- Historical performance comparison.
- Support for monitoring multiple APIs.

## 👨‍💻 Author

**Uma Mahesh**

B.Tech Student | Cybersecurity Enthusiast | Aspiring Software Developer

- GitHub: https://github.com/howrang23
- LinkedIn: https://www.linkedin.com/in/uma-mahesh-amudala-a3b248370/

---

⭐ If you find this project interesting, consider giving it a star!
