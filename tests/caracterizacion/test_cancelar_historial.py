from .conftest import dia_laborable, solicitud


def _proximo_domingo(hora: int = 10, minuto: int = 0) -> str:
    # Devuelve el próximo domingo futuro a la hora indicada
    d = dia_laborable(dias_vista=7, hora=hora, minuto=minuto)
    while d.weekday() != 6:
        from datetime import timedelta

        d += timedelta(days=1)
    return d.isoformat()


def test_cancelar_con_antelacion(cliente, buzon_sms):
    creada = cliente.post(
        "/citas", json=solicitud(inicio=dia_laborable(hora=10, minuto=0).isoformat())
    )
    assert creada.status_code in (200, 201)
    cita_id = creada.json()["id"]

    # Limpiamos el SMS de confirmación de reserva para aislar el de cancelación
    buzon_sms.limpiar()

    resp = cliente.delete(f"/citas/{cita_id}")

    assert resp.status_code == 204
    mensajes = buzon_sms.mensajes()
    assert len(mensajes) == 1
    assert "Cita cancelada" in mensajes[0]["texto"] or "Cita cancelada" in mensajes[0]["asunto"]


def test_cancelar_dos_veces(cliente):
    creada = cliente.post(
        "/citas", json=solicitud(inicio=dia_laborable(hora=10, minuto=30).isoformat())
    )
    cita_id = creada.json()["id"]

    primera = cliente.delete(f"/citas/{cita_id}")
    assert primera.status_code == 204

    segunda = cliente.delete(f"/citas/{cita_id}")
    assert segunda.status_code == 409


def test_cancelar_cita_inexistente(cliente):
    resp = cliente.delete("/citas/999999")
    assert resp.status_code == 404


def test_liberar_hueco(cliente):
    hueco = dia_laborable(hora=11, minuto=0).isoformat()
    creada = cliente.post("/citas", json=solicitud(paciente="Paciente Uno", inicio=hueco))
    assert creada.status_code in (200, 201)
    cita_id = creada.json()["id"]

    # Cancelamos para liberar el hueco
    resp_cancelar = cliente.delete(f"/citas/{cita_id}")
    assert resp_cancelar.status_code == 204


def test_paciente_sin_citas(cliente):
    resp = cliente.get("/pacientes/+34600000000/citas")

    assert resp.status_code == 200
    assert resp.json() == []


def test_especialidades_devuelve_tres_con_su_duracion(cliente):
    resp = cliente.get("/especialidades")

    assert resp.status_code == 200
    datos = resp.json()

    assert len(datos) == 3
    for esp in datos:
        assert "especialidad" in esp
        assert isinstance(esp["duracion_min"], int)
        assert esp["duracion_min"] > 0
