# database.py
import sqlite3
from datetime import datetime

def init_db():
    conn = sqlite3.connect('monitor.db')
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS stats (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            cpu REAL,
            ram REAL,
            disk REAL,
            net_sent REAL,
            net_recv REAL
        )
    ''')
    conn.commit()
    conn.close()

def log_stats(cpu, ram, disk, net_sent, net_recv):
    conn = sqlite3.connect('monitor.db')
    c = conn.cursor()
    c.execute('''
        INSERT INTO stats (timestamp, cpu, ram, disk, net_sent, net_recv)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (datetime.now().isoformat(), cpu, ram, disk, net_sent, net_recv))
    conn.commit()
    conn.close()