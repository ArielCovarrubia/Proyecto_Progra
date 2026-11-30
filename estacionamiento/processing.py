from collections import defaultdict
from functools import reduce
from datetime import datetime


def filtrar_pagos_por_periodo(pagos, desde, hasta):
    """Devuelve los pagos realizados entre dos fechas."""
    return list(
        filter(
            lambda pago: desde <= pago.registrado_en <= hasta,
            pagos
        )
    )


def obtener_importes(pagos):
    """Obtiene solamente los importes de una lista de pagos."""
    return list(map(lambda pago: pago.importe, pagos))


def calcular_total(pagos):
    """Suma los importes de todos los pagos."""
    return reduce(
        lambda total, pago: total + pago.importe,
        pagos,
        0
    )


def calcular_recaudacion_por_modalidad(pagos):
    """Agrupa la recaudación según la modalidad de pago."""
    recaudacion = defaultdict(int)

    for pago in pagos:
        recaudacion[pago.modalidad] += pago.importe

    return dict(recaudacion)


def generar_informe(pagos, desde, hasta):
    """Genera un resumen de recaudación para un período."""
    pagos_filtrados = filtrar_pagos_por_periodo(
        pagos, desde, hasta
    )

    return {
        "cantidad_pagos": len(pagos_filtrados),
        "total": calcular_total(pagos_filtrados),
        "por_modalidad": calcular_recaudacion_por_modalidad(
            pagos_filtrados
        ),
        "importes": obtener_importes(pagos_filtrados)
    }