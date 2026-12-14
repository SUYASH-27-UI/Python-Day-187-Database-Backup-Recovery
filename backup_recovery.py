
import sqlite3
import os
import shutil
from datetime import datetime

DB_NAME = "company.db"
BACKUP_DIR = "backups"


def connect_database():
    return sqlite3.connect(DB_NAME)


def initialize_database():
    with connect_database() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS employees (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                department TEXT NOT NULL,
                salary REAL NOT NULL
            )
        """)

    print("Database initialized successfully.")


def add_employee():
    name = input("Employee name: ").strip()
    department = input("Department: ").strip()

    try:
        salary = float(input("Salary: "))

        if not name or not department or salary <= 0:
            print("Invalid employee details.")
            return

        with connect_database() as conn:
            conn.execute(
                "INSERT INTO employees (name, department, salary) VALUES (?, ?, ?)",
                (name, department, salary)
            )

        print("Employee added successfully.")

    except ValueError:
        print("Enter a valid salary.")


def view_employees():
    with connect_database() as conn:
        records = conn.execute(
            "SELECT * FROM employees ORDER BY id"
        ).fetchall()

    print("\n===== EMPLOYEE RECORDS =====")

    if not records:
        print("No employees found.")
        return

    for record in records:
        print(record)


def create_backup():
    os.makedirs(BACKUP_DIR, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_name = f"company_backup_{timestamp}.db"
    backup_path = os.path.join(BACKUP_DIR, backup_name)

    with sqlite3.connect(DB_NAME) as source:
        with sqlite3.connect(backup_path) as destination:
            source.backup(destination)

    print("Backup created:", backup_path)


def list_backups():
    os.makedirs(BACKUP_DIR, exist_ok=True)

    backups = sorted(
        file for file in os.listdir(BACKUP_DIR)
        if file.endswith(".db")
    )

    print("\n===== AVAILABLE BACKUPS =====")

    if not backups:
        print("No backups available.")
        return []

    for index, filename in enumerate(backups, start=1):
        print(f"{index}. {filename}")

    return backups


def restore_backup():
    backups = list_backups()

    if not backups:
        return

    try:
        choice = int(input("Select backup number: "))

        if choice < 1 or choice > len(backups):
            print("Invalid backup selection.")
            return

        backup_path = os.path.join(BACKUP_DIR, backups[choice - 1])

        # Validate backup before restoring
        with sqlite3.connect(backup_path) as test_db:
            result = test_db.execute("PRAGMA integrity_check").fetchone()

            if not result or result[0] != "ok":
                print("Backup file is corrupted.")
                return

        confirmation = input(
            "This will replace the current database. Type YES to continue: "
        )

        if confirmation != "YES":
            print("Restore cancelled.")
            return

        # Create a safety backup of current database
        if os.path.exists(DB_NAME):
            create_backup()

        # Restore using SQLite backup API
        with sqlite3.connect(backup_path) as source:
            with connect_database() as destination:
                source.backup(destination)

        print("Database restored successfully.")

    except ValueError:
        print("Enter a valid backup number.")


def main():
    initialize_database()

    while True:
        print("\n===== DATABASE BACKUP MANAGER =====")
        print("1. Add Employee")
        print("2. View Employees")
        print("3. Create Backup")
        print("4. List Backups")
        print("5. Restore Backup")
        print("6. Exit")

        choice = input("Enter choice: ").strip()

        if choice == "1":
            add_employee()
        elif choice == "2":
            view_employees()
        elif choice == "3":
            create_backup()
        elif choice == "4":
            list_backups()
        elif choice == "5":
            restore_backup()
        elif choice == "6":
            print("Exiting...")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
