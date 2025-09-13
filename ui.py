# ui.py
# Ventana base (Tkinter) para la aplicación de Figuras geométricas.
# Todos los nombres de clases, métodos y variables son completos (sin abreviaturas).
# Esta versión incluye:
#   - Ventana principal con estilos básicos
#   - Selector de figura (Rectángulo, Cuadrado, Círculo, Triángulo)
#   - Campos de entrada dinámicos según la figura seleccionada
#   - Botones Calcular y Limpiar
#   - Área de resultados de solo lectura
#   - Validación de números decimales con punto
#   - Enter (Return) ejecuta Calcular
#   - Enfoque automático en el primer campo de cada figura

import tkinter as tk
from tkinter import ttk, messagebox
import re

# Importamos las clases de la capa de modelos (POO)
from modelos import Rectangulo, Cuadrado, Circulo, Triangulo


class FormularioFiguras(ttk.Frame):
    """
    Ventana principal de la aplicación.
    Contiene el título, el selector de figura, los campos de entrada dinámicos,
    los botones de acción y el área de resultados.
    """

    def __init__(self, ventanaPrincipal: tk.Tk):
        # Inicializa el Frame raíz y define margen interno (padding)
        super().__init__(ventanaPrincipal, padding=16)

        # 1) Configuración de la ventana principal
        ventanaPrincipal.title("Aplicación de Figuras Geométricas")
        ventanaPrincipal.geometry("700x500")
        ventanaPrincipal.resizable(False, False)  # fijo para evitar que se deforme el diseño

        # 2) Estilos básicos para un aspecto consistente
        estilo = ttk.Style()
        try:
            estilo.theme_use("clam")  # tema con colores consistentes en ttk
        except tk.TclError:
            pass
        estilo.configure("MarcoTarjeta.TFrame", background="#ffffff", relief="groove", borderwidth=1)
        estilo.configure("TButton", padding=6)
        estilo.configure("TLabel", padding=4)

        # 3) Distribución principal del Frame raíz
        self.grid(column=0, row=0, sticky="nsew")
        self.columnconfigure(0, weight=1)  # permite que la columna crezca si hiciera falta

        # 4) Título superior
        self.etiquetaTitulo = ttk.Label(
            self,
            text="Calculadora de Área y Perímetro de Figuras",
            font=("Segoe UI", 14, "bold"),
            name="etiquetaTitulo"
        )
        self.etiquetaTitulo.grid(column=0, row=0, sticky="w", pady=(0, 12))

        # 5) Marco central (tarjeta) que contendrá selector, campos, botones y resultados
        self.marcoTarjeta = ttk.Frame(self, style="MarcoTarjeta.TFrame", padding=12, name="marcoTarjeta")
        self.marcoTarjeta.grid(column=0, row=1, sticky="nsew")
        self.marcoTarjeta.columnconfigure(0, weight=1)
        self.marcoTarjeta.columnconfigure(1, weight=1)

        # 6) Selector de figura geométrica (Combobox)
        self.etiquetaFigura = ttk.Label(self.marcoTarjeta, text="Figura geométrica:", name="etiquetaFigura")
        self.etiquetaFigura.grid(column=0, row=0, sticky="w")

        self.selectorFigura = ttk.Combobox(
            self.marcoTarjeta,
            state="readonly",
            values=["Rectángulo", "Cuadrado", "Círculo", "Triángulo"],
            name="selectorFigura"
        )
        self.selectorFigura.grid(column=1, row=0, sticky="ew", padx=8, pady=4)

        # 7) Botones de acción (Calcular y Limpiar)
        self.botonCalcular = ttk.Button(
            self.marcoTarjeta,
            text="Calcular",
            name="botonCalcular",
            command=self.ejecutar_calculo  # enlazamos con el método que realiza los cálculos
        )
        self.botonCalcular.grid(column=0, row=1, sticky="w", pady=8)

        self.botonLimpiar = ttk.Button(
            self.marcoTarjeta,
            text="Limpiar",
            name="botonLimpiar",
            command=self.limpiar_formulario  # enlazamos con el método que limpia y reinicia
        )
        self.botonLimpiar.grid(column=1, row=1, sticky="e", pady=8)

        # Permitir que la tecla Enter ejecute el cálculo desde cualquier parte de la ventana
        self.marcoTarjeta.bind_all("<Return>", lambda e: self.ejecutar_calculo())

        # 8) Marco donde aparecerán los campos de entrada (dinámicos por figura)
        self.marcoCamposEntrada = ttk.Frame(self.marcoTarjeta, name="marcoCamposEntrada")
        self.marcoCamposEntrada.grid(column=0, row=2, columnspan=2, sticky="nsew", pady=(8, 8))
        self.marcoCamposEntrada.columnconfigure(0, weight=1)
        self.marcoCamposEntrada.columnconfigure(1, weight=1)

        # 9) Área de resultados (Text de solo lectura)
        self.etiquetaResultado = ttk.Label(self.marcoTarjeta, text="Resultado del cálculo:", name="etiquetaResultado")
        self.etiquetaResultado.grid(column=0, row=3, sticky="w", pady=(8, 4))

        self.cuadroTextoResultado = tk.Text(
            self.marcoTarjeta,
            height=5,
            width=60,
            state="disabled",   # modo solo lectura
            name="cuadroTextoResultado"
        )
        self.cuadroTextoResultado.grid(column=0, row=4, columnspan=2, sticky="ew")

        # 10) Nota inferior (información al usuario)
        self.etiquetaNota = ttk.Label(
            self,
            text="Entradas decimales con punto. Validaremos las cifras y mostraremos mensajes claros.",
            name="etiquetaNota"
        )
        self.etiquetaNota.grid(column=0, row=2, sticky="w", pady=8)

        # 11) Enlazamos el cambio del selector de figura a la actualización de campos
        self.selectorFigura.bind("<<ComboboxSelected>>", self.actualizar_campos_por_figura)

        # 12) Estado inicial: seleccionamos Rectángulo y pintamos sus campos
        self.selectorFigura.current(0)
        self.actualizar_campos_por_figura()

    # ---------------------------------------------------------
    # Métodos de construcción dinámica de campos de entrada
    # ---------------------------------------------------------

    def limpiar_marco_campos(self):
        """
        Elimina cualquier widget existente dentro del marco de campos de entrada.
        Esto permite redibujar los controles según la figura elegida.
        """
        for widget in self.marcoCamposEntrada.winfo_children():
            widget.destroy()

    def actualizar_campos_por_figura(self, evento=None):
        """
        Borra los campos actuales y crea nuevos campos según la figura seleccionada
        en el combobox self.selectorFigura. Además, enfoca el primer campo.
        """
        self.limpiar_marco_campos()
        figura = self.selectorFigura.get()
        fila = 0
        primer_campo_entry = None  # para asignar el enfoque al final

        if figura == "Rectángulo":
            etiqueta_base = ttk.Label(self.marcoCamposEntrada, text="Base del rectángulo:")
            etiqueta_base.grid(column=0, row=fila, sticky="w")
            self.entradaBaseRectangulo = ttk.Entry(self.marcoCamposEntrada, name="entradaBaseRectangulo")
            self.entradaBaseRectangulo.grid(column=1, row=fila, sticky="ew", padx=8, pady=4)
            fila += 1

            etiqueta_altura = ttk.Label(self.marcoCamposEntrada, text="Altura del rectángulo:")
            etiqueta_altura.grid(column=0, row=fila, sticky="w")
            self.entradaAlturaRectangulo = ttk.Entry(self.marcoCamposEntrada, name="entradaAlturaRectangulo")
            self.entradaAlturaRectangulo.grid(column=1, row=fila, sticky="ew", padx=8, pady=4)
            fila += 1

            primer_campo_entry = self.entradaBaseRectangulo

        elif figura == "Cuadrado":
            etiqueta_lado = ttk.Label(self.marcoCamposEntrada, text="Lado del cuadrado:")
            etiqueta_lado.grid(column=0, row=fila, sticky="w")
            self.entradaLadoCuadrado = ttk.Entry(self.marcoCamposEntrada, name="entradaLadoCuadrado")
            self.entradaLadoCuadrado.grid(column=1, row=fila, sticky="ew", padx=8, pady=4)
            fila += 1

            primer_campo_entry = self.entradaLadoCuadrado

        elif figura == "Círculo":
            etiqueta_radio = ttk.Label(self.marcoCamposEntrada, text="Radio del círculo:")
            etiqueta_radio.grid(column=0, row=fila, sticky="w")
            self.entradaRadioCirculo = ttk.Entry(self.marcoCamposEntrada, name="entradaRadioCirculo")
            self.entradaRadioCirculo.grid(column=1, row=fila, sticky="ew", padx=8, pady=4)
            fila += 1

            primer_campo_entry = self.entradaRadioCirculo

        elif figura == "Triángulo":
            # Campos para área
            etiqueta_base_t = ttk.Label(self.marcoCamposEntrada, text="Base del triángulo (para área):")
            etiqueta_base_t.grid(column=0, row=fila, sticky="w")
            self.entradaBaseTriangulo = ttk.Entry(self.marcoCamposEntrada, name="entradaBaseTriangulo")
            self.entradaBaseTriangulo.grid(column=1, row=fila, sticky="ew", padx=8, pady=4)
            fila += 1

            etiqueta_altura_t = ttk.Label(self.marcoCamposEntrada, text="Altura del triángulo (para área):")
            etiqueta_altura_t.grid(column=0, row=fila, sticky="w")
            self.entradaAlturaTriangulo = ttk.Entry(self.marcoCamposEntrada, name="entradaAlturaTriangulo")
            self.entradaAlturaTriangulo.grid(column=1, row=fila, sticky="ew", padx=8, pady=4)
            fila += 1

            # Separador visual
            ttk.Separator(self.marcoCamposEntrada).grid(column=0, row=fila, columnspan=2, sticky="ew", pady=6)
            fila += 1

            # Campos opcionales para perímetro (si se quieren calcular los 3 lados)
            etiqueta_lado_a = ttk.Label(self.marcoCamposEntrada, text="Lado A del triángulo (para perímetro):")
            etiqueta_lado_a.grid(column=0, row=fila, sticky="w")
            self.entradaLadoATriangulo = ttk.Entry(self.marcoCamposEntrada, name="entradaLadoATriangulo")
            self.entradaLadoATriangulo.grid(column=1, row=fila, sticky="ew", padx=8, pady=4)
            fila += 1

            etiqueta_lado_b = ttk.Label(self.marcoCamposEntrada, text="Lado B del triángulo (para perímetro):")
            etiqueta_lado_b.grid(column=0, row=fila, sticky="w")
            self.entradaLadoBTriangulo = ttk.Entry(self.marcoCamposEntrada, name="entradaLadoBTriangulo")
            self.entradaLadoBTriangulo.grid(column=1, row=fila, sticky="ew", padx=8, pady=4)
            fila += 1

            etiqueta_lado_c = ttk.Label(self.marcoCamposEntrada, text="Lado C del triángulo (para perímetro):")
            etiqueta_lado_c.grid(column=0, row=fila, sticky="w")
            self.entradaLadoCTriangulo = ttk.Entry(self.marcoCamposEntrada, name="entradaLadoCTriangulo")
            self.entradaLadoCTriangulo.grid(column=1, row=fila, sticky="ew", padx=8, pady=4)
            fila += 1

            primer_campo_entry = self.entradaBaseTriangulo

        # Enfoque automático en el primer campo creado para la figura seleccionada
        if primer_campo_entry is not None:
            primer_campo_entry.focus_set()

    # ---------------------------------------------------------
    # Métodos de validación, cálculo y utilitarios de UI
    # ---------------------------------------------------------

    def obtener_valor_decimal(self, entrada_widget: ttk.Entry, nombre_campo: str) -> float:
        """
        Lee el texto de un Entry y valida que sea un número decimal con punto.
        Acepta: 5, 5.0, .5, -3.2   Rechaza: 5,2  5..2  abc  vacío.
        Devuelve el float validado o lanza ValueError con un mensaje claro.
        """
        patron_decimal = re.compile(r'^[+-]?(\d+(\.\d+)?|\.\d+)$')
        texto = (entrada_widget.get() or "").strip()
        if not texto or not patron_decimal.match(texto):
            raise ValueError(f'El campo "{nombre_campo}" debe contener solo valores numéricos decimales (usa punto).')
        try:
            return float(texto)
        except Exception:
            raise ValueError(f'El campo "{nombre_campo}" no es un número decimal válido.')

    def mostrar_resultado(self, area: float, perimetro: float | None):
        """
        Muestra el resultado formateado en el cuadro de texto de solo lectura.
        Si el perímetro es None, muestra un mensaje indicándolo.
        """
        texto = f"Área: {area:.4f}\n"
        if perimetro is None:
            texto += "Perímetro: ingresa los tres lados del triángulo."
        else:
            texto += f"Perímetro: {perimetro:.4f}"

        self.cuadroTextoResultado.configure(state="normal")
        self.cuadroTextoResultado.delete("1.0", "end")
        self.cuadroTextoResultado.insert("1.0", texto)
        self.cuadroTextoResultado.configure(state="disabled")

    def limpiar_formulario(self):
        """
        Borra los campos de entrada actuales y el resultado,
        vuelve a seleccionar Rectángulo y reconstruye los campos por defecto.
        """
        for widget in self.marcoCamposEntrada.winfo_children():
            if isinstance(widget, ttk.Entry):
                widget.delete(0, "end")

        self.cuadroTextoResultado.configure(state="normal")
        self.cuadroTextoResultado.delete("1.0", "end")
        self.cuadroTextoResultado.configure(state="disabled")

        self.selectorFigura.current(0)
        self.actualizar_campos_por_figura()

        # Enfocar el primer campo de Rectángulo si existe
        if hasattr(self, "entradaBaseRectangulo"):
            self.entradaBaseRectangulo.focus_set()

    def ejecutar_calculo(self):
        """
        Obtiene la figura seleccionada, valida y lee los valores de entrada,
        crea el objeto de la figura (POO), calcula área y perímetro y
        muestra el resultado. Maneja errores de validación con messagebox.
        """
        figura_seleccionada = self.selectorFigura.get()

        try:
            if figura_seleccionada == "Rectángulo":
                base = self.obtener_valor_decimal(self.entradaBaseRectangulo, "Base del rectángulo")
                altura = self.obtener_valor_decimal(self.entradaAlturaRectangulo, "Altura del rectángulo")
                figura = Rectangulo(base, altura)
                self.mostrar_resultado(figura.area(), figura.perimetro())

            elif figura_seleccionada == "Cuadrado":
                lado = self.obtener_valor_decimal(self.entradaLadoCuadrado, "Lado del cuadrado")
                figura = Cuadrado(lado)
                self.mostrar_resultado(figura.area(), figura.perimetro())

            elif figura_seleccionada == "Círculo":
                radio = self.obtener_valor_decimal(self.entradaRadioCirculo, "Radio del círculo")
                figura = Circulo(radio)  # lanza ValueError si radio negativo
                self.mostrar_resultado(figura.area(), figura.perimetro())

            elif figura_seleccionada == "Triángulo":
                # Área con base y altura
                base = self.obtener_valor_decimal(self.entradaBaseTriangulo, "Base del triángulo")
                altura = self.obtener_valor_decimal(self.entradaAlturaTriangulo, "Altura del triángulo")

                # Lados opcionales para perímetro
                lado_a_texto = self.entradaLadoATriangulo.get().strip() if hasattr(self, "entradaLadoATriangulo") else ""
                lado_b_texto = self.entradaLadoBTriangulo.get().strip() if hasattr(self, "entradaLadoBTriangulo") else ""
                lado_c_texto = self.entradaLadoCTriangulo.get().strip() if hasattr(self, "entradaLadoCTriangulo") else ""

                lado_a = self.obtener_valor_decimal(self.entradaLadoATriangulo, "Lado A del triángulo") if lado_a_texto else None
                lado_b = self.obtener_valor_decimal(self.entradaLadoBTriangulo, "Lado B del triángulo") if lado_b_texto else None
                lado_c = self.obtener_valor_decimal(self.entradaLadoCTriangulo, "Lado C del triángulo") if lado_c_texto else None

                figura = Triangulo(base, altura, lado_a, lado_b, lado_c)
                area = figura.area()
                # El perímetro solo es posible si hay 3 lados, si no, mostramos None
                try:
                    perimetro = figura.perimetro()
                except ValueError:
                    perimetro = None

                self.mostrar_resultado(area, perimetro)

            else:
                # Caso imposible si el combobox está bien configurado
                self.mostrar_resultado(0.0, None)

        except ValueError as error:
            messagebox.showwarning("Entrada inválida", str(error))


def main():
    """
    Punto de entrada de la aplicación.
    Crea la ventana principal, instancia el formulario y arranca el loop de eventos.
    """
    ventana = tk.Tk()
    aplicacion = FormularioFiguras(ventana)
    ventana.name = "ventanaPrincipalFiguras"  # nombre lógico para depurar o validar
    ventana.mainloop()


if __name__ == "__main__":
    main()
