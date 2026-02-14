# Step-by-Step Guide to Run and Test the Secure System Monitor Microservice

This guide explains how to run and test the compiled System Monitor Microservice executable step by step using terminal/command prompt.

---

## 📌 Project Location

Ensure the project folder is available at:

```
C:\Users\aryan\Secure_System_Monitor
```

Folder Structure:

```
Secure_System_Monitor/
├── monitor.exe (or system_monitor.exe)
├── monitor.py
├── dist/
├── README.md
└── requirements.txt
```

---

# 🚀 METHOD 1: Run Using Executable (Recommended - No Python Required)

## Step 1: Open Command Prompt / Terminal

Press:

```
Win + R → type cmd → Enter
```

OR open terminal inside the folder using VS Code.

---

## Step 2: Navigate to the Project Directory

Run the following command:

```
cd C:\Users\aryan\Secure_System_Monitor
```

Verify files exist:

```
dir
```

You should see:

* monitor.exe (or system_monitor.exe)
* monitor.py
* dist folder

---

## Step 3: Run the Standalone Microservice Executable

Run:

```
.\monitor.exe
```

(If renamed as per assignment requirement, use:)

```
.\system_monitor.exe
```

---

## Step 4: Confirm Server Startup (Expected Terminal Output)

You should see:

```
* Serving Flask app 'monitor'
* Debug mode: off
* Running on http://127.0.0.1:5000
Press CTRL+C to quit
```

This confirms that the microservice is running successfully.

---

# 🌐 Step 5: Test the Application in Browser

Open any web browser and go to:

```
http://127.0.0.1:5000
```

This will display system monitoring data in JSON format including:

* Operating System
* CPU Usage Percentage
* Memory (RAM) Usage
* Disk Usage
* Timestamp

---

# 📊 Step 6: Test the Metrics API Endpoint

Open the metrics endpoint in your browser:

```
http://127.0.0.1:5000/metrics
```

Expected Output (Example):

```
{
  "system": "Windows",
  "cpu_percent": 10.5,
  "memory": {
    "total": ...,
    "used": ...,
    "percent": ...
  },
  "disk": {
    "total": ...,
    "used": ...,
    "percent": ...
  },
  "timestamp": "YYYY-MM-DD HH:MM:SS"
}
```

---

# 🖥️ Step 7: Understanding Terminal Logs (Important)

When you access the browser endpoints, the terminal will show logs like:

```
127.0.0.1 - - [DATE] "GET / HTTP/1.1" 200 -
127.0.0.1 - - [DATE] "GET /metrics HTTP/1.1" 200 -
```

Explanation:

* GET / → Homepage request
* GET /metrics → API metrics request
* 200 → Successful response (not an error)

These logs are normal for a Flask-based microservice.

---

# 🛑 Step 8: Stop the Microservice Server

To safely stop the server, press:

```
CTRL + C
```

This will:

* Terminate the Flask server
* Free port 5000
* Close the microservice

---

# 🔐 Notes for Evaluation / Testing

* The executable is standalone (no Python installation required)
* The server runs locally on 127.0.0.1:5000
* The application only reads system metrics (CPU, RAM, Disk)
* Terminal logs during API calls are expected behavior
* This project follows a Security-First pipeline:

  * Logic Layer: Python + Flask + psutil
  * Protection Layer: PyArmor Obfuscation (dist folder)
  * Compilation Layer: Nuitka Standalone Executable

---

# 🎓 Quick Test Checklist (For Professor / Evaluator)

1. Open terminal
2. Navigate to project folder
3. Run: .\monitor.exe
4. Open browser: [http://127.0.0.1:5000](http://127.0.0.1:5000)
5. Open API endpoint: [http://127.0.0.1:5000/metrics](http://127.0.0.1:5000/metrics)
6. Verify real-time CPU, Memory, and Disk metrics

If metrics are displayed successfully, the microservice is working correctly.
