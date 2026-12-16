import os

from flask import Flask, jsonify

app = Flask(__name__)


@app.get("/")
def index():
    return jsonify(message="Hello from Flask", version=os.getenv("APP_VERSION", "dev"))


@app.get("/healthz")
def healthz():
    return jsonify(status="ok"), 200


@app.get("/info")
def info():
    return jsonify(auteur="Ousma", projet="projet-devsecops"), 200

def lister():
    import subprocess
    subprocess.run("ls", shell=True)
