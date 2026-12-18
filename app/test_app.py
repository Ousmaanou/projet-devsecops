from app import app


def test_index():
    res = app.test_client().get("/")
    assert res.status_code == 200
    assert res.get_json()["message"] == "Bonjour depuis Flask, deploye par GitOps"


def test_healthz():
    res = app.test_client().get("/healthz")
    assert res.status_code == 200
    assert res.get_json() == {"status": "ok"}


def test_info_status():
    res = app.test_client().get("/info")
    assert res.status_code == 200


def test_info_contenu():
    res = app.test_client().get("/info")
    assert res.get_json()["auteur"] == "Ousma"
    assert res.get_json()["projet"] == "projet-devsecops"