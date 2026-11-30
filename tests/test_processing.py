from datetime import datetime
from types import SimpleNamespace

from estacionamiento.processing import (
    filtrar_pagos_por_periodo,
    obtener_importes,
    calcular_total,
    calcular_recaudacion_por_modalidad,
    generar_informe,
)


def crear_pagos():
    return [
        SimpleNamespace(
            importe=1000,
            modalidad="por_minuto",
            registrado_en=datetime(2026, 11, 1),
        ),
        SimpleNamespace(
            importe=5000,
            modalidad="diaria",
            registrado_en=datetime(2026, 11, 5),
        ),
        SimpleNamespace(
            importe=2000,
            modalidad="por_minuto",
            registrado_en=datetime(2026, 11, 10),
        ),
        SimpleNamespace(
            importe=45000,
            modalidad="mensual",
            registrado_en=datetime(2026, 11, 15),
        ),
    ]


def test_filtrar_pagos_por_periodo():
    pagos = crear_pagos()

    resultado = filtrar_pagos_por_periodo(
        pagos,
        datetime(2026, 11, 1),
        datetime(2026, 11, 10),
    )

    assert len(resultado) == 3


def test_obtener_importes():
    pagos = crear_pagos()

    assert obtener_importes(pagos) == [1000, 5000, 2000, 45000]


def test_calcular_total():
    pagos = crear_pagos()

    assert calcular_total(pagos) == 53000


def test_calcular_recaudacion_por_modalidad():
    pagos = crear_pagos()

    resultado = calcular_recaudacion_por_modalidad(pagos)

    assert resultado == {
        "por_minuto": 3000,
        "diaria": 5000,
        "mensual": 45000,
    }


def test_generar_informe():
    pagos = crear_pagos()

    informe = generar_informe(
        pagos,
        datetime(2026, 11, 1),
        datetime(2026, 11, 30),
    )

    assert informe["cantidad_pagos"] == 4
    assert informe["total"] == 53000
    assert informe["por_modalidad"]["por_minuto"] == 3000
    assert informe["por_modalidad"]["diaria"] == 5000
    assert informe["por_modalidad"]["mensual"] == 45000


def test_funciones_aceptan_lista_vacia():
    pagos = []

    assert obtener_importes(pagos) == []
    assert calcular_total(pagos) == 0
    assert calcular_recaudacion_por_modalidad(pagos) == {}

    informe = generar_informe(
        pagos,
        datetime(2026, 11, 1),
        datetime(2026, 11, 30),
    )

    assert informe["cantidad_pagos"] == 0
    assert informe["total"] == 0
