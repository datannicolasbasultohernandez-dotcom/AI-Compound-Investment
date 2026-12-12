import pandas as pd


def predecir_capital(modelo, capital_inicial,
                     aportacion_mensual, tasa_anual, años):

    datos = pd.DataFrame([{
        "capital_inicial": capital_inicial,
        "aportacion_mensual": aportacion_mensual,
        "tasa_anual": tasa_anual,
        "años": años
    }])

    prediccion = modelo.predict(datos)[0]

    return float(prediccion)