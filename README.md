# Python-Day-187-Database-Backup-Recovery
# Python Day 187 – Database Backup & Recovery

## Project Description
A Python application that manages employee records using SQLite and provides database backup and recovery functionality.

## Features
- Create employee records.
- View stored employees.
- Generate timestamped database backups.
- List available backups.
- Validate backup integrity.
- Restore a selected backup.
- Create a safety backup before restoration.

## Files
- `backup_recovery.py` – Main application.
- `company.db` – SQLite database generated automatically.
- `backups/` – Stores database backups.

## Requirements
- Python 3.x
- SQLite (included with standard Python installations).

## How to Run
```bash
python backup_recovery.py
```

## Concepts Used
SQLite, Database Backup, Recovery, File Handling, Exception Handling, and Data Integrity.

## Learning Outcome
Understand how database backup and recovery operations work using Python and SQLite.

## Note
This is an educational project. Always maintain separate backup copies for important production data.
