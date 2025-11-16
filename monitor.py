# monitor.py
import psutil
from database import log_stats
from config import CPU_THRESHOLD, RAM_THRESHOLD, DISK_THRESHOLD
import smtplib
from email.mime.text import MIMEText
import time

last_net = psutil.net_io_counters()
last_time = time.time()

def send_alert(component, value):
    msg = MIMEText(f"{component} usage is high: {value}%")
    msg['Subject'] = f"[ALERT] High {component} Usage"
    msg['From'] = "monitor@system.local"
    msg['To'] = "admin@example.com"

    try:
        with smtplib.SMTP(config.SMTP_SERVER, config.SMTP_PORT) as server:
            server.starttls()
            server.login(config.EMAIL_USER, config.EMAIL_PASS)
            server.send_message(msg)
    except Exception as e:
        print(f"Email failed: {e}")

alert_sent = {"cpu": False, "ram": False, "disk": False}

def get_stats():
    global last_net, last_time

    # CPU
    cpu = psutil.cpu_percent(interval=1)

    # RAM
    ram = psutil.virtual_memory().percent

    # Disk
    disk = psutil.disk_usage('/').percent

    # Network
    current_net = psutil.net_io_counters()
    current_time = time.time()
    delta_time = current_time - last_time
    if delta_time > 0:
        sent = (current_net.bytes_sent - last_net.bytes_sent) / delta_time / 1024  # KB/s
        recv = (current_net.bytes_recv - last_net.bytes_recv) / delta_time / 1024
    else:
        sent = recv = 0
    last_net = current_net
    last_time = current_time

    # Log to DB
    log_stats(cpu, ram, disk, sent, recv)

    # Alerts
    if cpu > CPU_THRESHOLD and not alert_sent["cpu"]:
        send_alert("CPU", cpu)
        alert_sent["cpu"] = True
    elif cpu <= CPU_THRESHOLD * 0.8:
        alert_sent["cpu"] = False

    if ram > RAM_THRESHOLD and not alert_sent["ram"]:
        send_alert("RAM", ram)
        alert_sent["ram"] = True
    elif ram <= RAM_THRESHOLD * 0.8:
        alert_sent["ram"] = False

    if disk > DISK_THRESHOLD and not alert_sent["disk"]:
        send_alert("Disk", disk)
        alert_sent["disk"] = True
    elif disk <= DISK_THRESHOLD * 0.8:
        alert_sent["disk"] = False

    return {
        "cpu": round(cpu, 1),
        "ram": round(ram, 1),
        "disk": round(disk, 1),
        "net_sent": round(sent, 1),
        "net_recv": round(recv, 1)
    }