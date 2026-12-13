from entrenamiento import obtener_modelo
from predicciones import predecir_capital
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="AI Compound Investment Assistant",
    page_icon="📈",
    layout="wide"
)

st.title("📈 AI Compound Investment Assistant")
st.caption("Simulador de interés compuesto con Machine Learning")

st.sidebar.title("MENÚ PRINCIPAL")

seccion = st.sidebar.radio(
    "Selecciona una sección",
    [
        "Inicio",
        "Calculadora",
        "Comparador",
        "Machine Learning",
        "Asistente IA"
    ]
)

if seccion == "Inicio":
    st.header("Bienvenido")
    st.write(
        "Plataforma educativa para simular inversiones "
        "mediante interés compuesto y herramientas de IA."
    )

elif seccion == "Calculadora":
    st.header("Calculadora de interés compuesto")

    col1, col2 = st.columns(2)

    with col1:
        capital = st.number_input(
            "Capital inicial ($)", min_value=0.0, value=5000.0
        )
        aportacion = st.number_input(
            "Aportación mensual ($)", min_value=0.0, value=500.0
        )

    with col2:
        tasa = st.number_input(
            "Tasa anual (%)", min_value=0.0, value=8.0
        )
        anios = st.number_input(
            "Años de inversión", min_value=1, value=10
        )

    if st.button("Calcular inversión", type="primary"):

        saldo = capital
        tasa_mensual = (1 + tasa / 100) ** (1 / 12) - 1

        historial = []

        for mes in range(1, int(anios * 12) + 1):
            saldo = saldo * (1 + tasa_mensual)
            saldo += aportacion

            historial.append({
                "Mes": mes,
                "Capital acumulado": saldo
            })

        total_aportado = capital + aportacion * anios * 12
        ganancia = saldo - total_aportado

        st.subheader("Resultados")

        c1, c2, c3 = st.columns(3)

        c1.metric("Capital final", f"${saldo:,.2f}")
        c2.metric("Total aportado", f"${total_aportado:,.2f}")
        c3.metric("Ganancia estimada", f"${ganancia:,.2f}")

        datos = pd.DataFrame(historial)

        st.subheader("Crecimiento de la inversión")
        st.line_chart(
            datos,
            x="Mes",
            y="Capital acumulado"
        )

        st.download_button(
            "Descargar resultados CSV",
            datos.to_csv(index=False).encode("utf-8"),
            "resultados_inversion.csv",
            "text/csv"
        )

elif seccion == "Comparador":
    st.header("Comparador de inversiones")

    st.write("Compara dos inversiones con diferentes condiciones.")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Inversión A")
        capital_a = st.number_input("Capital inicial A ($)", min_value=0.0, value=5000.0)
        aportacion_a = st.number_input("Aportación mensual A ($)", min_value=0.0, value=500.0)
        tasa_a = st.number_input("Tasa anual A (%)", min_value=0.0, value=8.0)

    with col2:
        st.subheader("Inversión B")
        capital_b = st.number_input("Capital inicial B ($)", min_value=0.0, value=5000.0)
        aportacion_b = st.number_input("Aportación mensual B ($)", min_value=0.0, value=500.0)
        tasa_b = st.number_input("Tasa anual B (%)", min_value=0.0, value=10.0)

    anios_comparacion = st.number_input(
        "Duración de la inversión (años)",
        min_value=1,
        value=10
    )

    if st.button("Comparar inversiones", type="primary"):

        def calcular(capital, aportacion, tasa, anios):
            saldo = capital
            tasa_mensual = (1 + tasa / 100) ** (1 / 12) - 1
            historial = []

            for mes in range(1, int(anios * 12) + 1):
                saldo *= (1 + tasa_mensual)
                saldo += aportacion
                historial.append({
                    "Mes": mes,
                    "Capital acumulado": saldo
                })

            total_aportado = capital + aportacion * anios * 12
            ganancia = saldo - total_aportado

            return saldo, total_aportado, ganancia, historial

        resultado_a = calcular(
            capital_a, aportacion_a, tasa_a, anios_comparacion
        )
        resultado_b = calcular(
            capital_b, aportacion_b, tasa_b, anios_comparacion
        )

        st.subheader("Resultados de la comparación")

        c1, c2 = st.columns(2)

        c1.metric("Capital final A", f"${resultado_a[0]:,.2f}")
        c2.metric("Capital final B", f"${resultado_b[0]:,.2f}")

        c1.metric("Ganancia A", f"${resultado_a[2]:,.2f}")
        c2.metric("Ganancia B", f"${resultado_b[2]:,.2f}")

        datos_a = pd.DataFrame(resultado_a[3])
        datos_b = pd.DataFrame(resultado_b[3])

        grafica = pd.DataFrame({
            "Mes": datos_a["Mes"],
            "Inversión A": datos_a["Capital acumulado"],
            "Inversión B": datos_b["Capital acumulado"]
        })

        st.subheader("Crecimiento de ambas inversiones")
        st.line_chart(grafica, x="Mes")

        if resultado_a[0] > resultado_b[0]:
            st.success("La inversión A termina con mayor capital.")
        elif resultado_b[0] > resultado_a[0]:
            st.success("La inversión B termina con mayor capital.")
        else:
            st.info("Ambas inversiones terminan con el mismo capital.")
elif seccion == "Machine Learning":
    st.header("Centro de Machine Learning")
    st.write("Predicción del capital final mediante Random Forest.")

    st.subheader("Datos de la inversión")

    col1, col2 = st.columns(2)

    with col1:
        capital_ml = st.number_input(
            "Capital inicial ($)",
            min_value=1000.0,
            value=10000.0,
            key="capital_ml"
        )

        aportacion_ml = st.number_input(
            "Aportación mensual ($)",
            min_value=100.0,
            value=1000.0,
            key="aportacion_ml"
        )

    with col2:
        tasa_ml = st.number_input(
            "Tasa anual (%)",
            min_value=0.0,
            max_value=20.0,
            value=8.0,
            key="tasa_ml"
        )

        anios_ml = st.number_input(
            "Años de inversión",
            min_value=1,
            max_value=30,
            value=10,
            key="anios_ml"
        )

    if st.button("Generar predicción con IA", type="primary"):

        try:
            with st.spinner("Cargando modelo de Machine Learning..."):

                modelo, metricas = obtener_modelo()

                prediccion = predecir_capital(
                    modelo,
                    capital_ml,
                    aportacion_ml,
                    tasa_ml / 100,
                    int(anios_ml)
                )

            total_aportado = (
                capital_ml + aportacion_ml * anios_ml * 12
            )

            ganancia = prediccion - total_aportado

            st.subheader("Resultado de la predicción")

            c1, c2, c3 = st.columns(3)

            c1.metric(
                "Capital final estimado",
                f"${prediccion:,.2f}"
            )

            c2.metric(
                "Total aportado",
                f"${total_aportado:,.2f}"
            )

            c3.metric(
                "Ganancia estimada",
                f"${ganancia:,.2f}"
            )

            st.subheader("Evaluación del modelo")

            c1, c2 = st.columns(2)

            c1.metric("Error MAE", f"${metricas['MAE']:,.2f}")
            c2.metric("R²", f"{metricas['R2']:.4f}")

            st.write(
                f"Datos de entrenamiento: "
                f"{metricas['datos_entrenamiento']:,}"
            )

            st.write(
                f"Datos de prueba: "
                f"{metricas['datos_prueba']:,}"
            )

            st.success("Predicción generada correctamente.")

            st.caption(
                "Esta es una simulación educativa basada en datos "
                "sintéticos. No representa rendimientos garantizados."
            )

        except Exception as error:
            st.error(f"No se pudo generar la predicción: {error}")

elif seccion == "Asistente IA":
    st.header("Asistente de inteligencia artificial")
    st.caption("Asistente educativo impulsado por Llama 3.2")

    import ollama

    if "historial_chat" not in st.session_state:
        st.session_state.historial_chat = []

    for mensaje in st.session_state.historial_chat:
        with st.chat_message(mensaje["role"]):
            st.markdown(mensaje["content"])

    pregunta = st.chat_input("Escribe tu pregunta sobre inversiones...")

    if pregunta:
        st.session_state.historial_chat.append({
            "role": "user",
            "content": pregunta
        })

        with st.chat_message("user"):
            st.markdown(pregunta)

        instrucciones = """
        Eres un asistente educativo especializado en:
        - Interés simple y compuesto.
        - Matemáticas financieras.
        - Ahorro e inversiones.
        - Tasas de interés y rendimientos.
        - Aportaciones mensuales.
        - Educación financiera.
        - Inteligencia artificial y Machine Learning.

        REGLAS:
        1. Responde exactamente a lo que pregunta el usuario.
        2. Explica con claridad y utiliza ejemplos cuando ayuden.
        3. Utiliza lenguaje sencillo y educativo.
        4. No inventes datos ni presentes rendimientos como garantizados.
        5. Responde siempre en español.
        """

        with st.chat_message("assistant"):
            try:
                with st.spinner("Llama 3.2 está pensando..."):
                    respuesta = ollama.chat(
                        model="llama3.2",
                        messages=[
                            {"role": "system", "content": instrucciones},
                            *st.session_state.historial_chat
                        ],
                        options={"temperature": 0.3}
                    )

                    texto = respuesta["message"]["content"].strip()
                    st.markdown(texto)

                    st.session_state.historial_chat.append({
                        "role": "assistant",
                        "content": texto
                    })

            except Exception as error:
                st.error(
                    "No se pudo conectar con Ollama. "
                    "Comprueba que esté abierto y que Llama 3.2 "
                    "esté instalado en tu computadora. "
                    f"Detalle: {error}"
                )
