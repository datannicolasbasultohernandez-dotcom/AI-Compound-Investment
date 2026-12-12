def dibujar_historial(ax, historial):

    ax.clear()

    años = historial["Mes"] / 12
    capital = historial["Capital"]

    ax.plot(
        años,
        capital,
        linewidth=2,
        label="Capital acumulado"
    )

    ax.set_title("Crecimiento del capital")
    ax.set_xlabel("Años")
    ax.set_ylabel("Capital en MXN")

    ax.grid(True, alpha=0.3)
    ax.legend()


def dibujar_comparacion(ax, resultados):

    ax.clear()

    nombres = list(resultados.keys())
    capitales = list(resultados.values())

    barras = ax.bar(nombres, capitales)

    ax.set_title("Comparación de escenarios")
    ax.set_ylabel("Capital final en MXN")

    ax.tick_params(axis="x", rotation=15)
    ax.grid(axis="y", alpha=0.3)

    for barra, valor in zip(barras, capitales):

        ax.text(
            barra.get_x() + barra.get_width() / 2,
            barra.get_height(),
            f"${valor:,.0f}",
            ha="center",
            va="bottom",
            fontsize=8
        )