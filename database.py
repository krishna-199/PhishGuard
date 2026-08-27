import sqlite3


def create_database():

    connection = sqlite3.connect("phishguard.db")

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS scans (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            scan_type TEXT NOT NULL,
            content TEXT NOT NULL,
            score INTEGER NOT NULL,
            risk_level TEXT NOT NULL,
            date TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()


def save_scan(scan_type, content, score, risk_level, date):

    connection = sqlite3.connect("phishguard.db")

    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO scans
        (scan_type, content, score, risk_level, date)
        VALUES (?, ?, ?, ?, ?)
    """, (scan_type, content, score, risk_level, date))

    connection.commit()
    connection.close()


def get_scans():

    connection = sqlite3.connect("phishguard.db")

    cursor = connection.cursor()

    cursor.execute("""
        SELECT id, scan_type, content, score, risk_level, date
        FROM scans
        ORDER BY id DESC
    """)

    scans = cursor.fetchall()

    connection.close()

    return scans


def get_statistics():

    connection = sqlite3.connect("phishguard.db")

    cursor = connection.cursor()

    cursor.execute("SELECT COUNT(*) FROM scans")
    total_scans = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM scans WHERE risk_level = 'HIGH'"
    )
    high_risk = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM scans WHERE risk_level = 'MEDIUM'"
    )
    medium_risk = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM scans WHERE risk_level = 'LOW'"
    )
    low_risk = cursor.fetchone()[0]

    connection.close()

    return total_scans, high_risk, medium_risk, low_risk