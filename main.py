import threading
import tkinter as tk
from tkinter import ttk, messagebox

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from calculadora import calcular_inversion
from entrenamiento import obtener_modelo
from predicciones import predecir_capital
from asistente import responder, probar_conexion
from visualizaciones import dibujar_historial, dibujar_comparacion


def dinero(valor):
    return f"${valor:,.2f} MXN"


class Aplicacion:

    def __init__(self, root):

        self.root = root
        self.root.title("AI Compound Investment Assistant")
        self.root.geometry("1100x780")
        self.root.minsize(900, 650)

        self.configurar_estilos()

        # Cargar o entrenar el modelo
        self.modelo, self.metricas = obtener_modelo()

        self.crear_interfaz()

    def configurar_estilos(self):

        self.colores = {
            "fondo": "#0B1120",
            "panel": "#111C30",
            "tarjeta": "#17243B",
            "azul": "#2563EB",
            "turquesa": "#06B6D4",
            "texto": "#F1F5F9",
            "secundario": "#94A3B8",
            "borde": "#263650",
            "verde": "#10B981",
            "rojo": "#EF4444"
        }

        self.root.configure(
            bg=self.colores["fondo"]
        )

        estilo = ttk.Style(self.root)
        estilo.theme_use("clam")

        estilo.configure(
            ".",
            font=("Segoe UI", 10)
        )

        estilo.configure(
            "TFrame",
            background=self.colores["fondo"]
        )

        estilo.configure(
            "TLabel",
            background=self.colores["fondo"],
            foreground=self.colores["texto"]
        )

        estilo.configure(
            "TButton",
            background=self.colores["azul"],
            foreground="white",
            padding=10,
            borderwidth=0
        )

        estilo.map(
            "TButton",
            background=[
                ("active", self.colores["turquesa"])
            ],
            foreground=[
                ("active", "white")
            ]
        )

        estilo.configure(
            "TNotebook",
            background=self.colores["fondo"],
            borderwidth=0
        )

        estilo.configure(
            "TNotebook.Tab",
            background=self.colores["panel"],
            foreground=self.colores["secundario"],
            padding=[18, 12],
            borderwidth=0
        )

        estilo.map(
            "TNotebook.Tab",
            background=[
                ("selected", self.colores["azul"])
            ],
            foreground=[
                ("selected", "white")
            ]
        )

        estilo.configure(
            "TEntry",
            fieldbackground=self.colores["panel"],
            foreground=self.colores["texto"],
            insertcolor="white",
            padding=8
        )

        estilo.configure(
            "TLabelframe",
            background=self.colores["fondo"],
            foreground=self.colores["texto"]
        )

        estilo.configure(
            "TLabelframe.Label",
            background=self.colores["fondo"],
            foreground=self.colores["turquesa"]
        )

    def crear_interfaz(self):

        # Encabezado principal
        encabezado = tk.Frame(
            self.root,
            bg="#111C30",
            height=110
        )
        encabezado.pack(fill="x")
        encabezado.pack_propagate(False)

        # Título
        tk.Label(
            encabezado,
            text="AI COMPOUND INVESTMENT ASSISTANT",
            bg="#111C30",
            fg="#F1F5F9",
            font=("Arial", 20, "bold")
        ).pack(pady=(20, 5))

        # Subtítulo
        tk.Label(
            encabezado,
            text="Smart Financial Analysis | Machine Learning | AI Assistant",
            bg="#111C30",
            fg="#06B6D4",
            font=("Arial", 10)
        ).pack()

        # Línea decorativa
        linea = tk.Frame(
            self.root,
            bg="#2563EB",
            height=3
        )
        linea.pack(fill="x")

        # Panel de navegación
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(
            fill="both",
            expand=True,
            padx=18,
            pady=18
        )

        # Pestañas
        self.tab_calculadora = ttk.Frame(self.notebook)
        self.tab_comparacion = ttk.Frame(self.notebook)
        self.tab_asistente = ttk.Frame(self.notebook)
        self.tab_modelo = ttk.Frame(self.notebook)

        self.notebook.add(
            self.tab_calculadora,
            text="  Calculadora  "
        )


        self.notebook.add(
            self.tab_comparacion,
            text="  Comparador  "
        )

        self.notebook.add(
            self.tab_asistente,
            text="  Asistente IA  "
        )

        self.notebook.add(
            self.tab_modelo,
            text="  Modelo IA  "
        )

        # Cargar las funciones originales
        self.crear_calculadora()
        self.crear_comparador()
        self.crear_asistente()
        self.crear_modelo()
    # ----------------------------------
    # PESTAÑA CALCULADORA
    # ----------------------------------

    def crear_calculadora(self):

        contenedor = ttk.Frame(self.tab_calculadora, padding=20)
        contenedor.pack(fill="both", expand=True)

        ttk.Label(
            contenedor,
            text="Simulador de interés compuesto",
            font=("Arial", 16, "bold")
        ).pack(anchor="w", pady=(0, 15))
        formulario = ttk.LabelFrame(
            contenedor,
            text="Datos de la simulación",
            padding=15
        )

        formulario.pack(fill="x")

        self.entradas = {}

        campos = [
            ("Capital inicial (MXN)", "10000"),
            ("Aportación mensual (MXN)", "1000"),
            ("Tasa anual (%)", "10"),
            ("Tiempo en años", "20")
        ]

        for fila, (nombre, valor) in enumerate(campos):
            ttk.Label(
                formulario,
                text=nombre
            ).grid(
                row=fila,
                column=0,
                sticky="w",
                pady=6
            )

            entrada = ttk.Entry(
                formulario,
                width=25
            )

            entrada.insert(0, valor)

            entrada.grid(
                row=fila,
                column=1,
                padx=15,
                pady=6
            )

            self.entradas[nombre] = entrada

        ttk.Button(
            formulario,
            text="Calcular inversión",
            command=self.calcular
        ).grid(
            row=4,
            column=0,
            columnspan=2,
            sticky="ew",
            pady=12
        )

        self.resultado_texto = ttk.Label(
            contenedor,
            text="Ingresa los datos y presiona Calcular.",
            font=("Arial", 11),
            justify="left"
        )

        self.resultado_texto.pack(
            anchor="w",
            pady=12
        )

        self.figura = Figure(
            figsize=(8, 3.2),
            dpi=100
        )

        self.ax = self.figura.add_subplot(111)

        self.canvas = FigureCanvasTkAgg(
            self.figura,
            master=contenedor
        )

        self.canvas.get_tk_widget().pack(
            fill="both",
            expand=True
        )

    def calcular(self):

        try:

            capital = float(
                self.entradas["Capital inicial (MXN)"].get()
            )

            mensual = float(
                self.entradas["Aportación mensual (MXN)"].get()
            )

            tasa = float(
                self.entradas["Tasa anual (%)"].get()
            ) / 100

            años = int(
                self.entradas["Tiempo en años"].get()
            )

            if not 0 <= tasa <= 0.20:
                raise ValueError(
                    "Utiliza una tasa entre 0% y 20%."
                )

            if años < 1 or años > 30:
                raise ValueError(
                    "El tiempo debe estar entre 1 y 30 años."
                )

            if capital < 0 or mensual < 0:
                raise ValueError(
                    "El capital y la aportación no pueden ser negativos."
                )

            resultado = calcular_inversion(
                capital,
                mensual,
                tasa,
                años
            )

            prediccion = predecir_capital(
                self.modelo,
                capital,
                mensual,
                tasa,
                años
            )

            texto = (
                f"Capital final matemático: "
                f"{dinero(resultado['capital_final'])}\n\n"

                f"Total aportado: "
                f"{dinero(resultado['total_aportado'])}\n\n"

                f"Ganancias simuladas: "
                f"{dinero(resultado['ganancias'])}\n\n"

                f"Estimación Random Forest: "
                f"{dinero(prediccion)}\n\n"

                f"Diferencia entre resultados: "
                f"{dinero(abs(prediccion - resultado['capital_final']))}"
            )

            self.resultado_texto.config(text=texto)

            dibujar_historial(
                self.ax,
                resultado["historial"]
            )

            self.figura.tight_layout()
            self.canvas.draw()

        except ValueError as error:

            messagebox.showerror(
                "Datos incorrectos",
                str(error)
            )

        except Exception as error:

            messagebox.showerror(
                "Error",
                str(error)
            )

    # ----------------------------------
    # PESTAÑA COMPARADOR
    # ----------------------------------

    def crear_comparador(self):

        contenedor = ttk.Frame(
            self.tab_comparacion,
            padding=20
        )

        contenedor.pack(fill="both", expand=True)

        ttk.Label(
            contenedor,
            text="Comparador de escenarios",
            font=("Arial", 16, "bold")
        ).pack(anchor="w", pady=10)

        ttk.Label(
            contenedor,
            text="Se utilizarán los datos de la calculadora y "
                 "cuatro tasas hipotéticas."
        ).pack(anchor="w", pady=5)

        ttk.Button(
            contenedor,
            text="Comparar escenarios",
            command=self.comparar
        ).pack(anchor="w", pady=12)

        self.comparacion_texto = ttk.Label(
            contenedor,
            text="Presiona el botón para realizar la comparación.",
            font=("Arial", 11),
            justify="left"
        )

        self.comparacion_texto.pack(
            anchor="w",
            pady=10
        )

        self.figura_comp = Figure(
            figsize=(8, 4),
            dpi=100
        )

        self.ax_comp = self.figura_comp.add_subplot(111)

        self.canvas_comp = FigureCanvasTkAgg(
            self.figura_comp,
            master=contenedor
        )

        self.canvas_comp.get_tk_widget().pack(
            fill="both",
            expand=True
        )

    def comparar(self):

        try:

            capital = float(
                self.entradas["Capital inicial (MXN)"].get()
            )

            mensual = float(
                self.entradas["Aportación mensual (MXN)"].get()
            )

            años = int(
                self.entradas["Tiempo en años"].get()
            )

            tasas = {
                "Conservador 4%": 0.04,
                "Moderado 8%": 0.08,
                "Optimista 12%": 0.12,
                "Muy optimista 15%": 0.15
            }

            resultados = {}

            for nombre, tasa in tasas.items():
                resultado = calcular_inversion(
                    capital,
                    mensual,
                    tasa,
                    años
                )

                resultados[nombre] = (
                    resultado["capital_final"]
                )

            texto = "\n".join(
                f"{nombre}: {dinero(valor)}"
                for nombre, valor in resultados.items()
            )

            self.comparacion_texto.config(
                text=texto
            )

            dibujar_comparacion(
                self.ax_comp,
                resultados
            )

            self.figura_comp.tight_layout()
            self.canvas_comp.draw()

        except Exception as error:

            messagebox.showerror(
                "Error de comparación",
                str(error)
            )

    # ----------------------------------
    # PESTAÑA ASISTENTE
    # ----------------------------------

    def crear_asistente(self):

        contenedor = ttk.Frame(
            self.tab_asistente,
            padding=20
        )

        contenedor.pack(fill="both", expand=True)

        ttk.Label(
            contenedor,
            text="Asistente educativo de IA",
            font=("Arial", 16, "bold")
        ).pack(anchor="w", pady=10)

        ttk.Label(
            contenedor,
            text="Pregunta sobre interés compuesto, inflación, "
                 "aportaciones o Machine Learning."
        ).pack(anchor="w", pady=5)

        self.chat = tk.Text(
            contenedor,
            height=20,
            wrap="word",
            font=("Arial", 11),
            state="disabled"
        )

        self.chat.pack(
            fill="both",
            expand=True,
            pady=12
        )

        entrada_frame = ttk.Frame(contenedor)
        entrada_frame.pack(fill="x")

        self.pregunta = ttk.Entry(
            entrada_frame,
            font=("Arial", 11)
        )

        self.pregunta.pack(
            side="left",
            fill="x",
            expand=True,
            padx=(0, 10)
        )

        self.pregunta.bind(
            "<Return>",
            lambda evento: self.enviar_pregunta()
        )

        ttk.Button(
            entrada_frame,
            text="Enviar",
            command=self.enviar_pregunta
        ).pack(side="right")

        self.agregar_mensaje(
            "IA",
            "¡Hola! Soy tu asistente educativo. "
            "Puedes preguntarme sobre interés compuesto "
            "y conceptos de inteligencia artificial."
        )

    def agregar_mensaje(self, emisor, mensaje):

        self.chat.config(state="normal")

        self.chat.insert(
            "end",
            f"{emisor}: {mensaje}\n\n"
        )

        self.chat.config(state="disabled")
        self.chat.see("end")

    def enviar_pregunta(self):

        pregunta = self.pregunta.get().strip()

        if not pregunta:
            return

        self.agregar_mensaje("Tú", pregunta)
        self.pregunta.delete(0, "end")

        self.agregar_mensaje("IA", "Estoy pensando en tu pregunta...")

        hilo = threading.Thread(
            target=self.procesar_respuesta,
            args=(pregunta,),
            daemon=True
        )

        hilo.start()

    def procesar_respuesta(self, pregunta):

        try:
            print("Conectando con Llama 3.2...")

            respuesta = responder(pregunta)

            print("Respuesta recibida correctamente.")

        except Exception as error:
            respuesta = f"Error al conectar con Ollama: {error}"
            print(respuesta)

        self.root.after(
            0,
            lambda: self.mostrar_respuesta(respuesta)
        )


    def mostrar_respuesta(self, respuesta):

        self.chat.config(state="normal")

        contenido = self.chat.get("1.0", "end")

        contenido = contenido.replace(
            "IA: Estoy pensando en tu pregunta...\n\n",
            ""
        )

        self.chat.delete("1.0", "end")
        self.chat.insert("1.0", contenido)

        self.chat.config(state="disabled")

        self.agregar_mensaje("IA", respuesta)
    # ----------------------------------
    # PESTAÑA INFORMACIÓN DEL MODELO
    # ----------------------------------

    def crear_modelo(self):

        contenedor = ttk.Frame(
            self.tab_modelo,
            padding=25
        )

        contenedor.pack(fill="both", expand=True)

        ttk.Label(
            contenedor,
            text="Información del modelo de Machine Learning",
            font=("Arial", 15, "bold")
        ).pack(anchor="w", pady=12)

        datos = self.metricas

        texto = (
            "Algoritmo: Random Forest Regressor\n\n"

            "Cantidad de árboles: 120\n\n"

            f"Datos de entrenamiento: "
            f"{datos['datos_entrenamiento']:,}\n\n"

            f"Datos de prueba: "
            f"{datos['datos_prueba']:,}\n\n"

            f"Error absoluto medio (MAE): "
            f"{dinero(datos['MAE'])}\n\n"

            f"Coeficiente R²: "
            f"{datos['R2']:.4f}\n\n"

            "Variables de entrada:\n"
            "- Capital inicial\n"
            "- Aportación mensual\n"
            "- Tasa anual\n"
            "- Tiempo en años\n\n"

            "Variable de salida:\n"
            "- Capital final estimado\n\n"

            "El modelo aprende de escenarios matemáticos "
            "simulados. Sus métricas no representan "
            "precisión sobre rendimientos reales."
        )

        ttk.Label(
            contenedor,
            text=texto,
            font=("Arial", 11),
            justify="left"
        ).pack(anchor="w", pady=10)


# ----------------------------------
# INICIAR APLICACIÓN
# ----------------------------------

if __name__ == "__main__":

    ventana = tk.Tk()

    try:

        app = Aplicacion(ventana)

        ventana.mainloop()

    except Exception as error:

        messagebox.showerror(
            "Error al iniciar",
            str(error)
        )

        ventana.destroy()


# This is a sample Python script.

# Press Mayús+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.


def print_hi(name):
    # Use a breakpoint in the code line below to debug your script.
    print(f'Hi, {name}')  # Press Ctrl+F8 to toggle the breakpoint.


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    print_hi('PyCharm')

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
