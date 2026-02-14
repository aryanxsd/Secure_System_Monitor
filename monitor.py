from flask import Flask, jsonify
import psutil
import platform
import time

app = Flask(__name__)

def get_system_metrics():
    return {
        "system": platform.system(),
        "cpu_percent": psutil.cpu_percent(interval=1),
        "memory": {
            "total": psutil.virtual_memory().total,
            "used": psutil.virtual_memory().used,
            "percent": psutil.virtual_memory().percent
        },
        "disk": {
            "total": psutil.disk_usage('/').total,
            "used": psutil.disk_usage('/').used,
            "percent": psutil.disk_usage('/').percent
        },
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
    }

@app.route("/")
def home():
    return jsonify({
        "service": "Secure System Monitor Microservice",
        "status": "running"
    })

@app.route("/metrics")
def metrics():
    return jsonify(get_system_metrics())

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
