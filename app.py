from flask import Flask, jsonify, render_template_string
import psutil
import socket
import time

app = Flask(__name__)

HTML = """
<html>
<head>
    <title>System Health Monitor</title>
    <style>
        body {
            background: #101827;
            color: white;
            font-family: Arial;
            text-align: center;
            padding: 50px;
        }
        .card {
            display: inline-block;
            background: #1e293b;
            padding: 30px;
            margin: 15px;
            border-radius: 12px;
            width: 180px;
        }
        h1 { color: #38bdf8; }
        h2 { color: #4ade80; }
    </style>
</head>
<body>
    <h1>Python System Health Monitor</h1>
    <p>Live Server Monitoring Dashboard</p>

    <div class="card">
        <h3>CPU Usage</h3>
        <h2>{{ cpu }}%</h2>
    </div>

    <div class="card">
        <h3>RAM Usage</h3>
        <h2>{{ ram }}%</h2>
    </div>

    <div class="card">
        <h3>Disk Usage</h3>
        <h2>{{ disk }}%</h2>
    </div>

    <div class="card">
        <h3>Hostname</h3>
        <h2>{{ hostname }}</h2>
    </div>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(
        HTML,
        cpu=psutil.cpu_percent(interval=1),
        ram=psutil.virtual_memory().percent,
        disk=psutil.disk_usage("/").percent,
        hostname=socket.gethostname()
    )

@app.route("/health")
def health():
    return jsonify({"status": "healthy"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)