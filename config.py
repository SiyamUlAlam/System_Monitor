# config.py
import os
from dotenv import load_dotenv

load_dotenv()

# Thresholds (%)
CPU_THRESHOLD = 80
RAM_THRESHOLD = 80
DISK_THRESHOLD = 90

# Email Settings (SMTP)
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
EMAIL_USER = os.getenv("EMAIL_USER")  # Set in .env
EMAIL_PASS = os.getenv("EMAIL_PASS")  # App password
ALERT_TO = os.getenv("ALERT_TO", "admin@example.com")