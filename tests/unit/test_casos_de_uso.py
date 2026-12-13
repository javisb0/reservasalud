"""Pruebas unitarias de los casos de uso: sin base de datos, sin red, sin reloj real."""
from datetime import datetime, timedelta

import pytest

from citas_api.aplicacion.citas import CancelarCita, ConsultarHistorial, ReservarCita
from citas_api.dominio.errores import (
    CitaNoEncontrada,
    DatosNoValidos,
    OperacionNoPermitida,
    SinDisponibilidad,
)

from tests.unit.dobles import NotificadorEspia, RelojFijo, RepositorioEnMemoria
AHORA = datetime(2026, 11, 23, 9, 0) # lunes
LUNES_10 = "2026-11-30T10:00:00"
@pytest.fixture
def repo():
    return RepositorioEnMemoria()

@pytest.fixture
def espia():
    return NotificadorEspia()

@pytest.fixture
def reservar(repo, espia):
    return ReservarCita(repo, espia, RelojFijo(AHORA))

def test_reserva_asigna_primer_profesional_libre_y_notifica(reservar, espia):
    cita = reservar("Paciente Uno", "600 111 222", "dermatologia", LUNES_10)
    assert (cita.id, cita.profesional.nombre) == (1, "Dr. Pablo Santos")
    assert cita.fin == datetime(2026, 11, 30, 10, 30)
    assert espia.enviados == [
        (
            "600111222",
            "Cita confirmada",
            "ReservaSalud: cita de dermatologia el 30/11/2026 a las 10:00"
            " con Dr. Pablo Santos. Ref. 1",
        )
    ]
    
def test_segunda_reserva_a_la_misma_hora_va_al_siguiente(reservar):
    reservar("A", "600111222", "dermatologia", LUNES_10)
    assert reservar("B", "600111333", "dermatologia", LUNES_10).profesional.id == 5

@pytest.fixture
def cancelar(repo, espia, reloj):
    return CancelarCita(repo, espia, reloj)

@pytest.fixture
def reloj():
    return RelojFijo(AHORA)

INICIO_CITA = datetime(2026, 11, 30, 10, 0) # Ponemos una fecha, en este caso Lunes 10

def test_sin_profesionales_libres(reservar, espia):
    reservar("A", "600111222", "dermatologia", LUNES_10)
    reservar("B", "600111333", "dermatologia", LUNES_10)
    assert len(espia.enviados) == 2  # solo hay dos dermatólogos en el fake

    with pytest.raises(SinDisponibilidad, match="No hay profesionales libres"):
        reservar("C", "600111444", "dermatologia", LUNES_10)

    assert len(espia.enviados) == 2  # la tercera no envía nada


def test_solicitud_no_valida(reservar, repo, espia):
    with pytest.raises(DatosNoValidos, match="Especialidad desconocida"):
        reservar("A", "600111222", "pediatria", LUNES_10)

    assert espia.enviados == []
    assert repo.historial("600111222") == []


def test_cancelar_cita(cancelar, espia):
    with pytest.raises(CitaNoEncontrada, match="La cita no existe"):
        cancelar(999)

    assert espia.enviados == []


def test_cancelar_cita_pasada(reservar, cancelar, reloj, repo, espia):
    cita = reservar("A", "600111222", "dermatologia", LUNES_10)
    reloj.momento = INICIO_CITA + timedelta(minutes=1)  # la cita ya empezó

    with pytest.raises(OperacionNoPermitida, match="La cita ya ha pasado"):
        cancelar(cita.id)

    assert repo.obtener(cita.id).estado == "activa"
    assert len(espia.enviados) == 1  # solo el SMS de la reserva


def test_cancelar_con_antelacion(reservar, cancelar, repo, espia):
    cita = reservar("A", "600 111 222", "dermatologia", LUNES_10)

    cancelar(cita.id)

    assert repo.obtener(cita.id).estado == "cancelada"
    assert espia.enviados[-1] == (
        "600111222",
        "Cita cancelada",
        "ReservaSalud: se ha cancelado su cita de dermatologia del 30/11/2026 a las 10:00."
        " Ref. 1",
    )


def test_cancelar_dos_veces(reservar, cancelar, espia):
    cita = reservar("A", "600111222", "dermatologia", LUNES_10)
    cancelar(cita.id)

    with pytest.raises(OperacionNoPermitida, match="La cita ya estaba cancelada"):
        cancelar(cita.id)

    assert len(espia.enviados) == 2  # reserva + una única cancelación


@pytest.mark.parametrize(
    ("antelacion", "se_permite"),
    [
        pytest.param(timedelta(hours=24, minutes=1), True, id="BVA_24h_1min_se_permite"),
        pytest.param(timedelta(hours=24), True, id="BVA_exactamente_24h_se_permite"),
        pytest.param(timedelta(hours=23, minutes=59), False, id="BVA_23h_59min_se_rechaza"),
    ],
)
def test_regla_de_24_horas(
    reservar, cancelar, reloj, repo, antelacion, se_permite
):
    cita = reservar("A", "600111222", "dermatologia", LUNES_10)
    reloj.momento = INICIO_CITA - antelacion

    if se_permite:
        cancelar(cita.id)
        assert repo.obtener(cita.id).estado == "cancelada"
    else:
        with pytest.raises(OperacionNoPermitida, match="24 horas de antelación"):
            cancelar(cita.id)
        assert repo.obtener(cita.id).estado == "activa"


def test_historial(reservar, repo):
    reservar("A", "600111222", "dermatologia", "2026-12-01T10:00:00")
    reservar("A", "600111222", "dermatologia", LUNES_10)

    citas = ConsultarHistorial(repo)("600 111 222")

    assert [c.inicio for c in citas] == [INICIO_CITA, datetime(2026, 12, 1, 10, 0)]

