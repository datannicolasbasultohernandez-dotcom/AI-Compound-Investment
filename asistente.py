import ollama

def probar_conexion():
    try:
        respuesta = ollama.chat(
            model="llama3.2",
            messages=[
                {
                    "role": "user",
                    "content": "Di hola en español."
                }
            ]
        )

        print("RESPUESTA DE OLLAMA:")
        print(respuesta["message"]["content"])

    except Exception as error:
        print("ERROR DE CONEXIÓN:")
        print(error)


MODELO = "llama3.2"


def crear_asistente():
    """
    Comprueba que el modelo de Ollama esté disponible.
    """
    try:
        ollama.show(MODELO)
        return True, None

    except Exception as error:
        print("Error al conectar con Ollama:", error)
        return False, None


def responder(pregunta, vectorizador=None, matriz=None):
    """
    Envía la pregunta a Llama 3.2 y devuelve su respuesta.
    """

    if not pregunta or not pregunta.strip():
        return "Escribe una pregunta para poder ayudarte."

    try:
        respuesta = ollama.chat(
            model=MODELO,
            messages=[
                {
                    "role": "system",
                    "content": """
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
                    2. No cambies el tema de la pregunta.
                    3. Explica con claridad y utiliza ejemplos cuando ayuden.
                    4. Utiliza un lenguaje sencillo y educativo.
                    5. Si no sabes algo, reconoce que no tienes suficiente información.
                    6. No inventes datos ni presentes rendimientos como garantizados.
                    7. Mantén las respuestas relacionadas con la pregunta.
                    8. Responde siempre en español.
                    """
                },
                {
                    "role": "user",
                    "content": pregunta
                }
            ],
            options={
                "temperature": 0.3
            }
        )

        return respuesta["message"]["content"].strip()

    except Exception as error:
        return (
            "No pude conectarme con el modelo de IA. "
            "Comprueba que Ollama esté abierto y que Llama 3.2 "
            "esté disponible. Error: " + str(error)
        )