import pytest

from tests.caracterizacion.conftest import dia_laborable, solicitud


@pytest.mark.parametrize(
    ("cambios", "detalle"),
    [
        ({"especialidad": "traumatologia"}, "Especialidad desconocida"),
        ({"especialidad": "oftalmologia"}, "Especialidad desconocida"),
        ({"especialidad": "neurologia"}, "Especialidad desconocida"),
        ({"especialidad": "pediatria"}, "Especialidad desconocida"),
        ({"especialidad": "psiquiatria"}, "Especialidad desconocida"),
    ],
)
def test_datos_no_validos_devuelven_422_sin_sms(cliente, buzon_sms, cambios, detalle):
    r = cliente.post("/citas", json=solicitud(**cambios))
    assert r.status_code == 422
    assert r.json() == {"detail": detalle}
    assert buzon_sms.mensajes() == []


def test_cardiologia_dura_45_minutos(cliente):
    inicio = dia_laborable(hora=9)

    r = cliente.post(
        "/citas", json=solicitud(especialidad="cardiologia", inicio=inicio.isoformat())
    )

    assert r.status_code == 201
    assert r.json()["fin"] == inicio.replace(minute=45).isoformat()
    assert r.json()["profesional"] == "Dra. Lucía Ferrer"


def test_segunda_reserva(cliente):
    inicio = dia_laborable(hora=10).isoformat()

    r1 = cliente.post("/citas", json=solicitud(especialidad="dermatologia", inicio=inicio))
    r2 = cliente.post(
        "/citas",
        json=solicitud(especialidad="dermatologia", inicio=inicio, telefono="600111333"),
    )

    assert (r1.status_code, r2.status_code) == (201, 201)
    assert r1.json()["profesional"] == "Dr. Pablo Santos"
    assert r2.json()["profesional"] == "Dra. Elena Vidal"
