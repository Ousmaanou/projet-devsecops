# projet-devsecops

Petite API Flask que je déploie sur un cluster EKS avec GitHub Actions et Argo CD.

## Les endpoints

- `/` : renvoie un message et la version de l'app
- `/healthz` : contrôle de santé, répond `{"status":"ok"}`
- `/info` : l'endpoint que j'ai ajouté, renvoie l'auteur et le nom du projet

## Lancer en local

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r app/requirements-dev.txt
pytest app --cov=app --cov-report=term
ruff check app
flask --app app/app run --port 5001
```

Sur Mac j'utilise le port 5001 parce que le 5000 est déjà pris par AirPlay.

## L'image Docker

```bash
docker build -t flask-demo --build-arg APP_VERSION=local .
docker run --rm -p 8080:8080 flask-demo
curl http://localhost:8080/
```

Le Dockerfile a 2 étapes : une étape `builder` en python 3.11-slim qui installe les dépendances dans `/install`, puis l'image finale en `distroless/python3-debian12:nonroot` où je copie juste les dépendances et `app.py`. L'app tourne avec gunicorn sur le port 8080.

## Taille de l'image

| Image | Sur le disque | Compressée |
|---|---|---|
| flask-demo (mon image) | 103 Mo | 21,6 Mo |
| python:3.11-slim | 215 Mo | 48,1 Mo |

Mon image est environ 2 fois plus petite, alors qu'elle contient en plus Flask, gunicorn et mon code.

## Sécurité de l'image

- utilisateur non root : `docker inspect` donne `65532`
- pas de shell : `docker run --entrypoint sh flask-demo` échoue avec `executable file not found`
- pas de pip ni d'outils de build dans l'image finale
