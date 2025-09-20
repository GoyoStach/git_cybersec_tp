#!/usr/bin/env python3
"""
Application web simple de démonstration
"""
import os
from flask import Flask

app = Flask(__name__)

@app.route('/')
def hello():
    return "Hello World! Application sécurisée."

if __name__ == '__main__':
    # Configuration depuis les variables d'environnement
    app.run(host='0.0.0.0', port=5000, debug=False)
