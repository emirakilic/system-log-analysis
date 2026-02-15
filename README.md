# System Log Analysis (SQL Server + Python)

This project is an end-to-end system log analysis application built with **SQL Server** and **Python**.

It simulates user activities such as logins, failed login attempts, and session durations, and performs analytical queries to extract meaningful insights. Results are visualized using Python.

---

## Features

- Relational database design for system logs
- User, session, and log tables with PK/FK relationships
- Analytical SQL queries for user activity analysis
- Python-based data analysis and visualization

---

## Tech Stack

- SQL Server (SSMS)
- Python 3
- pyodbc
- pandas
- matplotlib

---

## Database Schema

Tables:
- `Users`
- `Sessions`
- `Logs`

Key features:
- Primary & Foreign Keys
- Realistic log scenarios (LOGIN, FAILED LOGIN, DELETE_USER)
- Session tracking with login & logout times

---

## Analyses Performed

- Login count by user
- Failed login attempts by user
- Session duration analysis (minutes per user)

---

## How to Run

### 1) Install dependencies
```bash
pip install pyodbc pandas matplotlib
``` 

### 2) Run analysis
```bash
python -m src.analysis
```


## Sample Visualizations

**Login Count by User**  
![Login Count](report/login_count.png)

**Failed Logins by User**  
![Failed Logins](report/failed_logins.png)

**Session Duration (Minutes)**  
![Session Duration](report/session_duration.png)
