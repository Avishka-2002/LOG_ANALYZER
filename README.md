
# 📊 LogSentinel: NGINX Error Analyzer & System Error Merger

LogSentinel is a Python-based CLI tool that scans NGINX access logs for error responses (4xx and 5xx), merges them with system-level error data from an Excel file, and exports a unified report in CSV format. It’s designed for automation via `systemd` timers and is ideal for server admins, DevOps teams, and business owners who want scheduled insights into server health.

---

## 🚀 Features

- ✅ Parses NGINX access logs for error entries  
- ✅ Reads system error data from Excel (`.xlsx`)  
- ✅ Merges both sources into a single CSV report  
- ✅ CLI interface with customizable paths  
- ✅ Automatable via `systemd` service and timer  
- ✅ Lightweight and beginner-friendly


---

## 🧪 Installation

### 1. Clone the Repo

```bash
git clone https://github.com/Avishka-2002/LogSentinel.git
cd LogSentinel
```

### 2. Create and Activate Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate   # On Windows use: venv\Scripts\activate
```

> 🔒 **Why use a virtual environment?**  
> It keeps your project dependencies separate from the rest of your system. This avoids version conflicts and makes your setup cleaner—especially useful for beginners and automation setups.

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Deactivate When Done

```bash
deactivate
```

---

## ⚙️ Usage

### Run Manually

```bash
python src/sentinel.py \
  --logfile src/logs/access.log \
  --sysfile src/system/system_errors.xlsx \
  --output src/output/final_report.csv
```

### Output

✅ A CSV file with merged error data will be saved to `output/final_report.csv`.

---

## 🕒 Automate with systemd

### 1. Copy Service & Timer Files

```bash
sudo cp schedule/logsentinel.service /etc/systemd/system/
sudo cp schedule/logsentinel.timer /etc/systemd/system/
```

### 2. Reload systemd and Enable Timer

```bash
sudo systemctl daemon-reexec
sudo systemctl enable --now logsentinel.timer
```

### 3. Check Status

```bash
systemctl status logsentinel.timer
```

---

## 📁 Sample Data Format

### NGINX Log (`access.log`)

```
192.168.1.1 - - [10/Sep/2025:14:00:00 +0530] "GET /home HTTP/1.1" 200
192.168.1.2 - - [10/Sep/2025:14:01:00 +0530] "POST /login HTTP/1.1" 500
```

### System Error Excel (`system_errors.xlsx`)

| ip         | method | path     | status | Source  |
|------------|--------|----------|--------|---------|
| 127.0.0.1  | GET    | /error   | 500    | System  |

---

## 📜 License

This project is open-source and free to use under the MIT License.

---


# LOG_Analyzer
