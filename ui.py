# ui.py
# Ventana base (Tkinter) para la aplicación de Figuras geométricas
# Todos los nombres de clases, métodos y variables son completos, sin abreviaturas.

import tkinter as tk
from tkinter import ttk

class FormularioFiguras(ttk.Frame):
    """
    Ventana principal para la aplicación de cálculo de figuras.
    """

    def __init__(self, ventanaPrincipal: tk.Tk):
        super().__init__(ventanaPrincipal, padding=16)

        # Configuración de la ventana principal
        ventanaPrincipal.title("Aplicación de Figuras Geométricas")
        ventanaPrincipal.geometry("700x500")
        ventanaPrincipal.resizable(False, False)

        # Estilos básicos
        estilo = ttk.Style()
        try:
            estilo.theme_use("clam")
        except tk.TclError:
            pass
        estilo.configure("MarcoTarjeta.TFrame", background="#ffffff", relief="groove", borderwidth=1)
        estilo.configure("TButton", padding=6)
        estilo.configure("TLabel", padding=4)

        # Distribución principal
        self.grid(column=0, row=0, sticky="nsew")
        self.columnconfigure(0, weight=1)

        # Título superior
        self.etiquetaTitulo = ttk.Label(
            self,
            text="Calculadora de Área y Perímetro de Figuras",
            font=("Segoe UI", 14, "bold"),
            name="etiquetaTitulo"
        )
        self.etiquetaTitulo.grid(column=0, row=0, sticky="w", pady=(0, 12))

        # Marco central (tarjeta)
        self.marcoTarjeta = ttk.Frame(self, style="MarcoTarjeta.TFrame", padding=12, name="marcoTarjeta")
        self.marcoTarjeta.grid(column=0, row=1, sticky="nsew")
        self.marcoTarjeta.columnconfigure(0, weight=1)
        self.marcoTarjeta.columnconfigure(1, weight=1)

        # Selector de figura geométrica
        self.etiquetaFigura = ttk.Label(self.marcoTarjeta, text="Figura geométrica:", name="etiquetaFigura")
        self.etiquetaFigura.grid(column=0, row=0, sticky="w")

        self.selectorFigura = ttk.Combobox(
            self.marcoTarjeta,
            state="readonly",
            values=["Rectángulo", "Cuadrado", "Círculo", "Triángulo"],
            name="selectorFigura"
        )
        self.selectorFigura.grid(column=1, row=0, sticky="ew", padx=8, pady=4)

        # Botones de acción
        self.botonCalcular = ttk.Button(self.marcoTarjeta, text="Calcular", name="botonCalcular")
        self.botonCalcular.grid(column=0, row=1, sticky="w", pady=8)

        self.botonLimpiar = ttk.Button(self.marcoTarjeta, text="Limpiar", name="botonLimpiar")
        self.botonLimpiar.grid(column=1, row=1, sticky="e", pady=8)

        # Marco donde aparecerán los campos de entrada (cambia según la figura)
        self.marcoCamposEntrada = ttk.Frame(self.marcoTarjeta, name="marcoCamposEntrada")
        self.marcoCamposEntrada.grid(column=0, row=2, columnspan=2, sticky="nsew", pady=(8, 8))
        self.marcoCamposEntrada.columnconfigure(0, weight=1)
        self.marcoCamposEntrada.columnconfigure(1, weight=1)

        # Enlazar eventos (ya que selectorFigura EXISTE)
        self.selectorFigura.bind("<<ComboboxSelected>>", self.actualizar_campos_por_figura)

        # Estado inicial
        self.selectorFigura.current(0)
        self.actualizar_campos_por_figura()

        # Selector de figura geométrica
        self.etiquetaFigura = ttk.Label(self.marcoTarjeta, text="Figura geométrica:", name="etiquetaFigura")
        self.etiquetaFigura.grid(column=0, row=0, sticky="w")

        self.selectorFigura = ttk.Combobox(
            self.marcoTarjeta,
            state="readonly",
            values=["Rectángulo", "Cuadrado", "Círculo", "Triángulo"],
            name="selectorFigura"
        )
        self.selectorFigura.grid(column=1, row=0, sticky="ew", padx=8, pady=4)

        # Botones de acción
        self.botonCalcular = ttk.Button(self.marcoTarjeta, text="Calcular", name="botonCalcular")
        self.botonCalcular.grid(column=0, row=1, sticky="w", pady=8)

        self.botonLimpiar = ttk.Button(self.marcoTarjeta, text="Limpiar", name="botonLimpiar")
        self.botonLimpiar.grid(column=1, row=1, sticky="e", pady=8)

        # Nota inferior
        self.etiquetaNota = ttk.Label(
            self,
            text="Entradas decimales con punto. Validaremos más adelante.",
            name="etiquetaNota"
        )
        self.etiquetaNota.grid(column=0, row=2, sticky="w", pady=8)

    def limpiar_marco_campos(self):
        for widget in self.marcoCamposEntrada.winfo_children():
            widget.destroy()

    def actualizar_campos_por_figura(self, evento=None):
        self.limpiar_marco_campos()
        figura = self.selectorFigura.get()
        fila = 0

        if figura == "Rectángulo":
            self.etiquetaBaseRectangulo = ttk.Label(self.marcoCamposEntrada, text="Base del rectángulo:")
            self.etiquetaBaseRectangulo.grid(column=0, row=fila, sticky="w")
            self.entradaBaseRectangulo = ttk.Entry(self.marcoCamposEntrada, name="entradaBaseRectangulo")
            self.entradaBaseRectangulo.grid(column=1, row=fila, sticky="ew", padx=8, pady=4); fila += 1

            self.etiquetaAlturaRectangulo = ttk.Label(self.marcoCamposEntrada, text="Altura del rectángulo:")
            self.etiquetaAlturaRectangulo.grid(column=0, row=fila, sticky="w")
            self.entradaAlturaRectangulo = ttk.Entry(self.marcoCamposEntrada, name="entradaAlturaRectangulo")
            self.entradaAlturaRectangulo.grid(column=1, row=fila, sticky="ew", padx=8, pady=4); fila += 1

        elif figura == "Cuadrado":
            self.etiquetaLadoCuadrado = ttk.Label(self.marcoCamposEntrada, text="Lado del cuadrado:")
            self.etiquetaLadoCuadrado.grid(column=0, row=fila, sticky="w")
            self.entradaLadoCuadrado = ttk.Entry(self.marcoCamposEntrada, name="entradaLadoCuadrado")
            self.entradaLadoCuadrado.grid(column=1, row=fila, sticky="ew", padx=8, pady=4); fila += 1

        elif figura == "Círculo":
            self.etiquetaRadioCirculo = ttk.Label(self.marcoCamposEntrada, text="Radio del círculo:")
            self.etiquetaRadioCirculo.grid(column=0, row=fila, sticky="w")
            self.entradaRadioCirculo = ttk.Entry(self.marcoCamposEntrada, name="entradaRadioCirculo")
            self.entradaRadioCirculo.grid(column=1, row=fila, sticky="ew", padx=8, pady=4); fila += 1

        elif figura == "Triángulo":
            self.etiquetaBaseTriangulo = ttk.Label(self.marcoCamposEntrada, text="Base del triángulo (para área):")
            self.etiquetaBaseTriangulo.grid(column=0, row=fila, sticky="w")
            self.entradaBaseTriangulo = ttk.Entry(self.marcoCamposEntrada, name="entradaBaseTriangulo")
            self.entradaBaseTriangulo.grid(column=1, row=fila, sticky="ew", padx=8, pady=4); fila += 1

            self.etiquetaAlturaTriangulo = ttk.Label(self.marcoCamposEntrada, text="Altura del triángulo (para área):")
            self.etiquetaAlturaTriangulo.grid(column=0, row=fila, sticky="w")
            self.entradaAlturaTriangulo = ttk.Entry(self.marcoCamposEntrada, name="entradaAlturaTriangulo")
            self.entradaAlturaTriangulo.grid(column=1, row=fila, sticky="ew", padx=8, pady=4); fila += 1

            ttk.Separator(self.marcoCamposEntrada).grid(column=0, row=fila, columnspan=2, sticky="ew", pady=6); fila += 1

            self.etiquetaLadoATriangulo = ttk.Label(self.marcoCamposEntrada, text="Lado A del triángulo (para perímetro):")
            self.etiquetaLadoATriangulo.grid(column=0, row=fila, sticky="w")
            self.entradaLadoATriangulo = ttk.Entry(self.marcoCamposEntrada, name="entradaLadoATriangulo")
            self.entradaLadoATriangulo.grid(column=1, row=fila, sticky="ew", padx=8, pady=4); fila += 1

            self.etiquetaLadoBTriangulo = ttk.Label(self.marcoCamposEntrada, text="Lado B del triángulo (para perímetro):")
            self.etiquetaLadoBTriangulo.grid(column=0, row=fila, sticky="w")
            self.entradaLadoBTriangulo = ttk.Entry(self.marcoCamposEntrada, name="entradaLadoBTriangulo")
            self.entradaLadoBTriangulo.grid(column=1, row=fila, sticky="ew", padx=8, pady=4); fila += 1

            self.etiquetaLadoCTriangulo = ttk.Label(self.marcoCamposEntrada, text="Lado C del triángulo (para perímetro):")
            self.etiquetaLadoCTriangulo.grid(column=0, row=fila, sticky="w")
            self.entradaLadoCTriangulo = ttk.Entry(self.marcoCamposEntrada, name="entradaLadoCTriangulo")
            self.entradaLadoCTriangulo.grid(column=1, row=fila, sticky="ew", padx=8, pady=4); fila += 1


def main():
    ventana = tk.Tk()
    aplicacion = FormularioFiguras(ventana)
    ventana.name = "ventanaPrincipalFiguras"
    ventana.mainloop()


if __name__ == "__main__":
    main()
