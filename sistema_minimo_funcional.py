#!/usr/bin/env python3
"""
✅ SISTEMA MÍNIMO FUNCIONAL - Solo endpoints básicos
"""
from flask import Flask, jsonify
import os

app = Flask(__name__)

@app.route('/')
def home():
    return jsonify({"status": "active", "system": "Chizhevsky AI Minimal"})

@app.route('/api/status')
def status():
    return jsonify({"status": "ok", "timestamp": "2025-09-21T03:00:00Z"})

def run_flask():
    port = int(os.environ.get('FLASK_PORT', '27777'))
    app.run(host='0.0.0.0', port=port, debug=False)

if __name__ == '__main__':
    print(f"🚀 Sistema mínimo iniciado en http://localhost:{os.environ.get('FLASK_PORT', '27777')}")
    run_flask()
