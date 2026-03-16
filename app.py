from flask import Flask, jsonify
import datetime
import socket
import os
import platform

app = Flask(__name__)

visit_count = 0

@app.route('/')
def home():
    global visit_count
    visit_count += 1
    return jsonify({
        "message": "Aplikacja DevOps!",
        "visit_count": visit_count,
        "hostname": socket.gethostname(),
        "timestamp": datetime.datetime.now().isoformat(),
        "running_in": "Docker Container"
    })

@app.route('/health')
def health():
    return jsonify({
        "status": "healthy",
        "version": os.getenv("APP_VERSION", "1.0.0"),
        "environment": os.getenv("ENVIRONMENT", "development")
    }), 200

@app.route('/info')
def info():
    return jsonify({
        "app": "devops-demo",
        "author": "DevOps Learner",
        "tech_stack": {
            "language": "Python 3.11",
            "framework": "Flask",
            "containerization": "Docker",
            "ci_cd": "GitHub Actions"
        },
        "system": {
            "os": platform.system(),
            "python": platform.python_version(),
            "hostname": socket.gethostname()
        }
    })

@app.route('/api/status')
def status():
    return jsonify({
        "services": {
            "web_app": "running",
            "database": "connected",
            "cache": "connected"
        }
    })

if __name__ == '__main__':
    port = int(os.getenv("PORT", 5000))
    print(f"Starting app on port {port}...")
    app.run(host='0.0.0.0', port=port, debug=False)