import pandas as pd


def calcular_inversion(capital_inicial, aportacion_mensual,
                       tasa_anual, años):

    if capital_inicial < 0 or aportacion_mensual < 0:
        raise ValueError("El capital y la aportación no pueden ser negativos.")

    if tasa_anual < 0 or años <= 0:
        raise ValueError("La tasa no puede ser negativa y los años deben ser positivos.")

    tasa_mensual = (1 + tasa_anual) ** (1 / 12) - 1
    total_meses = int(años * 12)

    capital = float(capital_inicial)
    historial = []

    historial.append({
        "Mes": 0,
        "Capital": capital
    })

    for mes in range(1, total_meses + 1):

        # Primero se generan intereses
        capital *= (1 + tasa_mensual)

        # Después se realiza la aportación mensual
        capital += aportacion_mensual

        historial.append({
            "Mes": mes,
            "Capital": capital
        })

    total_aportado = (
        capital_inicial +
        aportacion_mensual * total_meses
    )

    ganancias = capital - total_aportado

    return {
        "capital_final": capital,
        "total_aportado": total_aportado,
        "ganancias": ganancias,
        "historial": pd.DataFrame(historial)
    }