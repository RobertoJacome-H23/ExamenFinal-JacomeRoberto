from fastapi.testclient import TestClient
from backend.app.main import app

client = TestClient(app)

def test_health():
    r = client.get("/")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"

def test_valid_post():
    payload = {
        "capacidad": 10000,
        "objetos": [
            {"nombre": "Fondo_A", "peso": 2000, "ganancia": 1500},
            {"nombre": "Fondo_B", "peso": 4000, "ganancia": 3500},
            {"nombre": "Fondo_C", "peso": 5000, "ganancia": 4000},
            {"nombre": "Fondo_D", "peso": 3000, "ganancia": 2500},
            {"nombre": "Fondo_E", "peso": 1500, "ganancia": 1800},
        ]
    }
    r = client.post("/optimizar", json=payload)
    assert r.status_code == 200
    data = r.json()
    assert set(data["seleccionados"]) == set(["Fondo_B", "Fondo_C", "Fondo_E"])
    assert data["ganancia_total"] == 9300
    assert data["peso_total"] == 10000

def test_error_capacidad_negativa():
    payload = {"capacidad": -1, "objetos": [{"nombre": "A", "peso": 1, "ganancia": 1}]}
    r = client.post("/optimizar", json=payload)
    assert r.status_code == 400
    assert "no puede ser negativa" in r.json()["detail"]
