import pytest

from .conftest import solicitud


@pytest.mark.parametrize(
    ("inicio", "es_valida"),
    [
        # Clases de equivalencia
        ("2026-12-14T07:30:00", False),
        ("2026-12-14T08:30:00", True),
        ("2026-12-14T19:45:00", False),
        ("2026-12-14T10:49:00", False),
        ("2026-12-13T10:00:00", False),
        # Valores límite: Apertura (08:00)
        ("2026-12-14T07:45:00", False),
        ("2026-12-14T08:00:00", True),
        ("2026-12-14T08:15:00", True),
        # Valores límite: Último inicio (19:30)
        ("2026-12-14T19:15:00", True),
        ("2026-12-14T19:30:00", True),
        ("2026-12-14T19:45:00", False),
    ],
    ids=[
        "CE_antes_apertura_07_30",
        "CE_dentro_horario_valido_08_30",
        "CE_despues_ultimo_inicio_19_45",
        "CE_minuto_no_multiplo_15_10_49",
        "CE_fin_de_semana_domingo_10_00",
        "BVA_apertura_justo_debajo_07_45",
        "BVA_apertura_en_el_limite_08_00",
        "BVA_apertura_justo_encima_08_15",
        "BVA_ultimo_inicio_justo_debajo_19_15",
        "BVA_ultimo_inicio_en_el_limite_19_30",
        "BVA_ultimo_inicio_justo_encima_19_45",
    ],
)
def test_horario_inicio_cita(cliente, inicio: str, es_valida: bool):
    resp = cliente.post("/citas", json=solicitud(inicio=inicio))

    if es_valida:
        assert resp.status_code in (200, 201)
    else:
        assert resp.status_code == 422
