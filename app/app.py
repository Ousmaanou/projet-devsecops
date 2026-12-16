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

def calcul_sans_test(n):
    total = 0
    for i in range(n):
        if i % 2 == 0:
            total += i
        else:
            total -= 1
    resultat = total * 2
    if resultat > 100:
        resultat = 100
    elif resultat < 0:
        resultat = 0
    message = f"resultat {resultat}"
    return message
