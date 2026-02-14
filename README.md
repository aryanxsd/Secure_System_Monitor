# Secure System Monitor Microservice

## Assignment: Obfuscated Secure Microservice

### Project Overview

This project is a Python-based System Monitor Microservice that performs sensitive system monitoring operations and is delivered as a single standalone executable (.exe). The application collects real-time system metrics such as CPU usage, Memory (RAM) usage, and Disk usage and exposes them through a local web server.

The project follows a Security-First Build Pipeline as required in the assignment:

* Logic Layer (Python Monitoring Script)
* Protection Layer (PyArmor Obfuscation)
* Compilation Layer (Nuitka Standalone EXE)

---

## System Architecture (Security-First Pipeline)

### 1. Logic Layer

* Language: Python 3.12
* Framework: Flask
* Library: psutil
* Function: Collects CPU, Memory, and Disk metrics and serves them via a local API.

### 2. Protection Layer (Code Obfuscation)

* Tool Used: PyArmor
* Purpose: Obfuscates the source code to prevent reverse engineering.
* Output: Obfuscated scripts stored inside the `dist/` folder.

### 3. Compilation Layer (Executable Generation)

* Tool Used: Nuitka
* Method: Onefile standalone compilation
* Output: `monitor.exe` (fully standalone executable)
* Benefit: No Python installation required on target machine.

---

## Features

* Real-time CPU Usage Monitoring
* RAM (Memory) Usage Tracking
* Disk Usage Monitoring
* Timestamped System Metrics
* Local Microservice API (Flask Server)
* Obfuscated Source Code (Security)
* Standalone Executable (.exe)
* No External Dependencies Required at Runtime

---

## How to Run the Application

### Method 1: Using Executable (Recommended)

1. Navigate to the project folder.
2. Run the executable:

   ```bash
   monitor.exe
   ```
3. Open your browser and visit:

   ```
   http://127.0.0.1:5000
   ```

The system metrics will be displayed in JSON format.

---

## API Endpoint

### GET /

Returns real-time system metrics:

* Operating System
* CPU Percentage
* Memory Usage (Total, Used, Percentage)
* Disk Usage (Total, Used, Percentage)
* Timestamp

---

## Technologies Used

* Python 3.12
* Flask (Web Server)
* psutil (System Monitoring)
* PyArmor (Code Obfuscation)
* Nuitka (Compilation to EXE)

---

## Project Folder Structure

```
Secure_System_Monitor/
├── monitor.py              # Original Python Logic Script
├── monitor.exe             # Final Standalone Executable (Compiled)
├── dist/                   # Obfuscated Files (PyArmor Output)
├── README.md               # Project Documentation
└── requirements.txt        # Project Dependencies
```

---

## Security Notes

* The executable is locally compiled and self-developed.
* Windows Defender may flag compiled/obfuscated executables as false positives due to heuristic detection.
* The application does NOT:

  * Access external networks
  * Modify system files
  * Execute remote commands
  * Collect personal data
* It only reads system metrics using safe system calls.

---

## Assignment Compliance Checklist

| Requirement                 | Status      |
| --------------------------- | ----------- |
| System Monitoring Script    | Completed   |
| CPU, RAM, Disk Metrics      | Implemented |
| Code Obfuscation (PyArmor)  | Implemented |
| Standalone EXE (Nuitka)     | Implemented |
| Security-First Architecture | Implemented |
| Local Microservice Server   | Implemented |

---

## Author

Name: (Priyanshu Aryan)
Project: Obfuscated Secure Microservice
Platform: Windows (Standalone EXE)

---

## Disclaimer

This project is developed strictly for academic and educational purposes as part of a secure microservice assignment. The executable is safe, locally built, and does not contain any malicious functionality.
