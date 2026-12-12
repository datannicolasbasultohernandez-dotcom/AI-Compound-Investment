import numpy as np
import pandas as pd
import joblib
import json

from pathlib import Path
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score


BASE = Path(__file__).resolve().parent
CARPETA_DATOS = BASE / "datos"
CARPETA_MODELOS = BASE / "modelos"

CARPETA_DATOS.mkdir(exist_ok=True)
CARPETA_MODELOS.mkdir(exist_ok=True)

RUTA_MODELO = CARPETA_MODELOS / "modelo_interes.pkl"
RUTA_DATOS = CARPETA_DATOS / "escenarios.csv"
RUTA_METRICAS = CARPETA_MODELOS / "metricas.json"


def generar_datos(cantidad=10000):

    np.random.seed(42)

    datos = pd.DataFrame({
        "capital_inicial": np.random.uniform(
            1000, 100000, cantidad
        ),

        "aportacion_mensual": np.random.uniform(
            100, 10000, cantidad
        ),

        "tasa_anual": np.random.uniform(
            0, 0.20, cantidad
        ),

        "años": np.random.randint(
            1, 31, cantidad
        )
    })

    tasa_mensual = (
        (1 + datos["tasa_anual"]) ** (1 / 12) - 1
    )

    meses = datos["años"] * 12

    factor = (1 + tasa_mensual) ** meses

    anualidad = np.where(
        tasa_mensual > 0,
        (factor - 1) / np.where(
            tasa_mensual > 0, tasa_mensual, 1
        ),
        meses
    )

    capital_final = (
        datos["capital_inicial"] * factor +
        datos["aportacion_mensual"] * anualidad
    )

    datos["capital_final"] = capital_final

    return datos


def entrenar_modelo():

    datos = generar_datos()

    datos.to_csv(RUTA_DATOS, index=False)

    columnas = [
        "capital_inicial",
        "aportacion_mensual",
        "tasa_anual",
        "años"
    ]

    X = datos[columnas]
    y = datos["capital_final"]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=42
    )

    modelo = RandomForestRegressor(
        n_estimators=120,
        max_depth=18,
        min_samples_leaf=2,
        random_state=42,
        n_jobs=-1
    )

    print("Entrenando modelo de Machine Learning...")

    modelo.fit(X_train, y_train)

    predicciones = modelo.predict(X_test)

    mae = mean_absolute_error(
        y_test, predicciones
    )

    r2 = r2_score(
        y_test, predicciones
    )

    metricas = {
        "MAE": float(mae),
        "R2": float(r2),
        "datos_entrenamiento": len(X_train),
        "datos_prueba": len(X_test)
    }

    joblib.dump(modelo, RUTA_MODELO)

    with open(RUTA_METRICAS, "w", encoding="utf-8") as archivo:
        json.dump(metricas, archivo, indent=4)

    print("Modelo entrenado y guardado.")

    return modelo, metricas


def obtener_modelo():

    if RUTA_MODELO.exists() and RUTA_METRICAS.exists():

        modelo = joblib.load(RUTA_MODELO)

        with open(RUTA_METRICAS, "r", encoding="utf-8") as archivo:
            metricas = json.load(archivo)

        print("Modelo cargado desde archivo.")

        return modelo, metricas

    return entrenar_modelo()