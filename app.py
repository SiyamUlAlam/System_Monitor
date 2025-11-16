# app.py
from flask import Flask, render_template
from flask_socketio import SocketIO, emit
import threading
import time
from monitor import get_stats
from database import init_db

app = Flask(__name__)
socketio = SocketIO(app, cors_allowed_origins="*")

# Initialize DB
init_db()

def emit_stats():
    while True:
        stats = get_stats()
        socketio.emit('update', stats)
        time.sleep(2)

@app.route('/')
def index():
    return render_template('index.html')

@socketio.on('connect')
def handle_connect():
    print('Client connected')

if __name__ == '__main__':
    # Start background thread
    thread = threading.Thread(target=emit_stats, daemon=True)
    thread.start()
    socketio.run(app, host='0.0.0.0', port=5000, debug=False)