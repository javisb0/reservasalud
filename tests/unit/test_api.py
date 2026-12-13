from datetime import datetime

import pytest
from fastapi.testclient import TestClient
from tests.unit.dobles import NotificadorEspia, RelojFijo, RepositorioEnMemoria

from citas_api.api.app import Dependencias, crear_app, dependencias_de_produccion

AHORA = datetime(2026, 11, 23, 9, 0)  # lunes

SOLICITUD = {
    "paciente": "Paciente Uno",
    "telefono": "600111222",
    "especialidad": "dermatologia",
    "inicio": "2026-11-30T10:00:00",
}


@pytest.fixture
def espia():
    return NotificadorEspia()


@pytest.fixture
def cliente(espia):
    app = crear_app(Dependencias(RepositorioEnMemoria(), espia, RelojFijo(AHORA)))
    return TestClient(app)


def test_cancelar_cita_inexistente(cliente):
    r = cliente.delete("/citas/999")

    assert r.status_code == 404
    assert r.json() == {"detail": "La cita no existe"}


def test_especialidad_desconocida(cliente, espia):
    r = cliente.post("/citas", json={**SOLICITUD, "especialidad": "pediatria"})

    assert r.status_code == 422
    assert r.json() == {"detail": "Especialidad desconocida"}
    assert espia.enviados == []


def test_sin_profesionales_libres(cliente):
    cliente.post("/citas", json=SOLICITUD)
    cliente.post("/citas", json={**SOLICITUD, "telefono": "600111333"})

    r = cliente.post("/citas", json={**SOLICITUD, "telefono": "600111444"})

    assert r.status_code == 409
    assert r.json() == {"detail": "No hay profesionales libres"}


def test_reservar_y_consultar_historial(cliente):
    r = cliente.post("/citas", json=SOLICITUD)
    assert r.status_code == 201
    assert r.json()["profesional"] == "Dr. Pablo Santos"

    historial = cliente.get("/pacientes/600111222/citas")

    assert historial.status_code == 200
    assert [c["estado"] for c in historial.json()] == ["activa"]


def test_sin_database_url_el_arranque_falla_con_mensaje_claro(monkeypatch):
    monkeypatch.delenv("DATABASE_URL", raising=False)

    with pytest.raises(RuntimeError, match="DATABASE_URL"):
        dependencias_de_produccion()
