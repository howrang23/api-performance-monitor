from flask import Flask, render_template
import requests
import time
import sqlite3

app = Flask(__name__)

conn = sqlite3.connect("monitor.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS api_logs(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    response_time REAL,
    status_code INTEGER
)
""")

conn.commit()


@app.route("/")
def home():

    url = "https://api.github.com"

    start = time.time()

    response = requests.get(url)

    end = time.time()

    response_time = round((end - start) * 1000, 2)

    cursor.execute(
        "INSERT INTO api_logs(response_time,status_code) VALUES (?,?)",
        (response_time, response.status_code)
    )

    conn.commit()

    cursor.execute("SELECT COUNT(*) FROM api_logs")
    total_requests = cursor.fetchone()[0]

    cursor.execute("SELECT AVG(response_time) FROM api_logs")
    avg_time = round(cursor.fetchone()[0], 2)

    cursor.execute("SELECT MIN(response_time) FROM api_logs")
    min_time = round(cursor.fetchone()[0], 2)

    cursor.execute("SELECT MAX(response_time) FROM api_logs")
    max_time = round(cursor.fetchone()[0], 2)

    return render_template(
        "index.html",
        status_code=response.status_code,
        response_time=response_time,
        total_requests=total_requests,
        avg_time=avg_time,
        min_time=min_time,
        max_time=max_time
    )


if __name__ == "__main__":
    app.run(debug=True)