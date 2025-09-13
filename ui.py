# ui.py
# Interfaz Tkinter para calcular área y perímetro de Rectángulo, Cuadrado, Círculo y Triángulo.
# - Nombres completos (sin abreviaturas).
# - Campos de entrada dinámicos según la figura.
# - Validación de decimales con punto.
# - Resultados con 4 decimales.
# - Panel lateral de imagen (opcional con Pillow).
# Nota: requiere modelos.py con Rectangulo, Cuadrado, Circulo, Triangulo.

import tkinter as tk
from tkinter import ttk, messagebox
import tkinter.font as tkfont
import re
from pathlib import Path

# Imágenes (opcional). Si no hay Pillow, mostraremos texto de respaldo.
try:
    from PIL import Image, ImageTk  # pip install pillow
except ImportError:
    Image = ImageTk = None

# Lógica POO (asegúrate de tener modelos.py en el mismo directorio)
from modelos import Rectangulo, Cuadrado, Circulo, Triangulo


class FormularioFiguras(ttk.Frame):
    """
    Ventana principal de la aplicación.
    Contiene: título, selector de figura, campos dinámicos, botones y resultados.
    """

    def __init__(self, ventana_principal: tk.Tk):
        super().__init__(ventana_principal, padding=16)

        # 1) Configuración de la ventana
        ventana_principal.title("Aplicación de Figuras Geométricas")
        ventana_principal.geometry("900x520")   # un poco más ancho para la imagen lateral
        ventana_principal.resizable(False, False)

        # 2) Estilos básicos y fuentes
        estilo = ttk.Style()
        try:
            estilo.theme_use("clam")
        except tk.TclError:
            pass
        estilo.configure("MarcoRaiz.TFrame", background="#f5f6f8")
        estilo.configure("MarcoTarjeta.TFrame", background="#ffffff", relief="groove", borderwidth=1)
        estilo.configure("TButton", padding=6)
        estilo.configure("TLabel", padding=4)

        # Fuentes seguras usando tkfont.Font (evita errores con espacios en el nombre de la familia)
        self.fuente_titulo = tkfont.Font(family="Segoe UI", size=14, weight="bold")
        self.fuente_subtitulo = tkfont.Font(family="Segoe UI", size=10, weight="bold")
        self.fuente_base = tkfont.Font(family="Segoe UI", size=10)

        # 3) Frame raíz
        self.configure(style="MarcoRaiz.TFrame")
        self.grid(column=0, row=0, sticky="nsew")
        self.columnconfigure(0, weight=1)

        # 4) Título
        self.etiqueta_titulo = ttk.Label(
            self, text="Calculadora de Área y Perímetro de Figuras", font=self.fuente_titulo, name="etiquetaTitulo"
        )
        self.etiqueta_titulo.grid(column=0, row=0, sticky="w", pady=(0, 12))

        # 5) Tarjeta central
        self.marco_tarjeta = ttk.Frame(self, style="MarcoTarjeta.TFrame", padding=12, name="marcoTarjeta")
        self.marco_tarjeta.grid(column=0, row=1, sticky="nsew")
        # columnas: 0 etiquetas, 1 entradas, 2 imagen
        self.marco_tarjeta.columnconfigure(0, weight=1)
        self.marco_tarjeta.columnconfigure(1, weight=1)
        self.marco_tarjeta.columnconfigure(2, weight=0)  # fija para imagen

        # 6) Panel de imagen (derecha)
        self.marco_imagen = ttk.Frame(self.marco_tarjeta, style="MarcoTarjeta.TFrame", padding=8, name="marcoImagen")
        self.marco_imagen.grid(column=2, row=0, rowspan=6, sticky="nsew", padx=(12, 0))
        self.etiqueta_imagen_titulo = ttk.Label(
            self.marco_imagen, text="Vista de la figura", font=self.fuente_subtitulo
        )
        self.etiqueta_imagen_titulo.grid(column=0, row=0, sticky="w", pady=(0, 8))
        self.etiqueta_imagen_figura = ttk.Label(self.marco_imagen)  # aquí va la imagen o el texto de respaldo
        self.etiqueta_imagen_figura.grid(column=0, row=1, sticky="n", pady=4)

        # 7) Selector de figura
        self.etiqueta_figura = ttk.Label(self.marco_tarjeta, text="Figura geométrica:", font=self.fuente_base)
        self.etiqueta_figura.grid(column=0, row=0, sticky="w")
        self.selector_figura = ttk.Combobox(
            self.marco_tarjeta,
            state="readonly",
            values=["Rectángulo", "Cuadrado", "Círculo", "Triángulo"],
            name="selectorFigura"
        )
        self.selector_figura.grid(column=1, row=0, sticky="ew", padx=8, pady=4)

        # 8) Botones
        self.boton_calcular = ttk.Button(
            self.marco_tarjeta, text="Calcular", command=self.ejecutar_calculo, name="botonCalcular"
        )
        self.boton_calcular.grid(column=0, row=1, sticky="w", pady=8)
        self.boton_limpiar = ttk.Button(
            self.marco_tarjeta, text="Limpiar", command=self.limpiar_formulario, name="botonLimpiar"
        )
        self.boton_limpiar.grid(column=1, row=1, sticky="e", pady=8)

        # Enter ejecuta Calcular
        self.marco_tarjeta.bind_all("<Return>", lambda e: self.ejecutar_calculo())

        # 9) Marco de campos dinámicos
        self.marco_campos_entrada = ttk.Frame(self.marco_tarjeta, name="marcoCamposEntrada")
        self.marco_campos_entrada.grid(column=0, row=2, columnspan=2, sticky="nsew", pady=(8, 8))
        self.marco_campos_entrada.columnconfigure(0, weight=1)
        self.marco_campos_entrada.columnconfigure(1, weight=1)

        # 10) Resultado
        self.etiqueta_resultado = ttk.Label(self.marco_tarjeta, text="Resultado del cálculo:", font=self.fuente_subtitulo)
        self.etiqueta_resultado.grid(column=0, row=3, sticky="w", pady=(8, 4))
        self.cuadro_texto_resultado = tk.Text(
            self.marco_tarjeta, height=5, width=60, state="disabled", name="cuadroTextoResultado"
        )
        self.cuadro_texto_resultado.grid(column=0, row=4, columnspan=2, sticky="ew")

        # 11) Nota
        self.etiqueta_nota = ttk.Label(
            self, text="Usa punto decimal. Ejemplos válidos: 5, 5.0, .5, -3.2", font=self.fuente_base
        )
        self.etiqueta_nota.grid(column=0, row=2, sticky="w", pady=8)

        # 12) Eventos y estado inicial
        self.selector_figura.bind("<<ComboboxSelected>>", self.actualizar_campos_por_figura)
        self.selector_figura.current(0)
        self.actualizar_campos_por_figura()

        # 13) Cargar imágenes una sola vez y mostrar la inicial
        self.inicializar_imagenes()
        self.mostrar_imagen_figura(self.selector_figura.get())

    # ---------------------- Construcción dinámica ----------------------

    def limpiar_marco_campos(self):
        """Elimina widgets existentes en el marco de campos para reconstruirlos."""
        for widget in self.marco_campos_entrada.winfo_children():
            widget.destroy()

    def actualizar_campos_por_figura(self, evento=None):
        """Crea los campos adecuados según la figura seleccionada y enfoca el primero."""
        self.limpiar_marco_campos()
        figura = self.selector_figura.get()
        fila = 0
        primer_entry = None

        if figura == "Rectángulo":
            ttk.Label(self.marco_campos_entrada, text="Base del rectángulo:", font=self.fuente_base)\
               .grid(column=0, row=fila, sticky="w")
            self.entrada_base_rectangulo = ttk.Entry(self.marco_campos_entrada, name="entradaBaseRectangulo")
            self.entrada_base_rectangulo.grid(column=1, row=fila, sticky="ew", padx=8, pady=4); fila += 1

            ttk.Label(self.marco_campos_entrada, text="Altura del rectángulo:", font=self.fuente_base)\
               .grid(column=0, row=fila, sticky="w")
            self.entrada_altura_rectangulo = ttk.Entry(self.marco_campos_entrada, name="entradaAlturaRectangulo")
            self.entrada_altura_rectangulo.grid(column=1, row=fila, sticky="ew", padx=8, pady=4); fila += 1

            primer_entry = self.entrada_base_rectangulo

        elif figura == "Cuadrado":
            ttk.Label(self.marco_campos_entrada, text="Lado del cuadrado:", font=self.fuente_base)\
               .grid(column=0, row=fila, sticky="w")
            self.entrada_lado_cuadrado = ttk.Entry(self.marco_campos_entrada, name="entradaLadoCuadrado")
            self.entrada_lado_cuadrado.grid(column=1, row=fila, sticky="ew", padx=8, pady=4); fila += 1
            primer_entry = self.entrada_lado_cuadrado

        elif figura == "Círculo":
            ttk.Label(self.marco_campos_entrada, text="Radio del círculo:", font=self.fuente_base)\
               .grid(column=0, row=fila, sticky="w")
            self.entrada_radio_circulo = ttk.Entry(self.marco_campos_entrada, name="entradaRadioCirculo")
            self.entrada_radio_circulo.grid(column=1, row=fila, sticky="ew", padx=8, pady=4); fila += 1
            primer_entry = self.entrada_radio_circulo

        elif figura == "Triángulo":
            ttk.Label(self.marco_campos_entrada, text="Base del triángulo (para área):", font=self.fuente_base)\
               .grid(column=0, row=fila, sticky="w")
            self.entrada_base_triangulo = ttk.Entry(self.marco_campos_entrada, name="entradaBaseTriangulo")
            self.entrada_base_triangulo.grid(column=1, row=fila, sticky="ew", padx=8, pady=4); fila += 1

            ttk.Label(self.marco_campos_entrada, text="Altura del triángulo (para área):", font=self.fuente_base)\
               .grid(column=0, row=fila, sticky="w")
            self.entrada_altura_triangulo = ttk.Entry(self.marco_campos_entrada, name="entradaAlturaTriangulo")
            self.entrada_altura_triangulo.grid(column=1, row=fila, sticky="ew", padx=8, pady=4); fila += 1

            ttk.Separator(self.marco_campos_entrada).grid(column=0, row=fila, columnspan=2, sticky="ew", pady=6); fila += 1

            ttk.Label(self.marco_campos_entrada, text="Lado A del triángulo (para perímetro):", font=self.fuente_base)\
               .grid(column=0, row=fila, sticky="w")
            self.entrada_lado_a_triangulo = ttk.Entry(self.marco_campos_entrada, name="entradaLadoATriangulo")
            self.entrada_lado_a_triangulo.grid(column=1, row=fila, sticky="ew", padx=8, pady=4); fila += 1

            ttk.Label(self.marco_campos_entrada, text="Lado B del triángulo (para perímetro):", font=self.fuente_base)\
               .grid(column=0, row=fila, sticky="w")
            self.entrada_lado_b_triangulo = ttk.Entry(self.marco_campos_entrada, name="entradaLadoBTriangulo")
            self.entrada_lado_b_triangulo.grid(column=1, row=fila, sticky="ew", padx=8, pady=4); fila += 1

            ttk.Label(self.marco_campos_entrada, text="Lado C del triángulo (para perímetro):", font=self.fuente_base)\
               .grid(column=0, row=fila, sticky="w")
            self.entrada_lado_c_triangulo = ttk.Entry(self.marco_campos_entrada, name="entradaLadoCTriangulo")
            self.entrada_lado_c_triangulo.grid(column=1, row=fila, sticky="ew", padx=8, pady=4); fila += 1

            primer_entry = self.entrada_base_triangulo

        # Enfocar el primer campo creado
        if primer_entry is not None:
            primer_entry.focus_set()

        # Actualiza imagen lateral
        self.mostrar_imagen_figura(figura)

    # ------------------------- Utilidades de UI -------------------------

    def obtener_valor_decimal(self, entrada_widget: ttk.Entry, nombre_campo: str) -> float:
        """
        Valida un número decimal con punto. Acepta 5, 5.0, .5, -3.2. Rechaza 5,2 5..2 abc vacío.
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
        """Pinta el área y el perímetro con 4 decimales en el cuadro de resultados."""
        texto = f"Área: {area:.4f}\n"
        if perimetro is None:
            texto += "Perímetro: ingresa los tres lados del triángulo."
        else:
            texto += f"Perímetro: {perimetro:.4f}"

        self.cuadro_texto_resultado.configure(state="normal")
        self.cuadro_texto_resultado.delete("1.0", "end")
        self.cuadro_texto_resultado.insert("1.0", texto)
        self.cuadro_texto_resultado.configure(state="disabled")

    def limpiar_formulario(self):
        """Limpia entradas y resultados, y vuelve a Rectángulo como estado inicial."""
        for widget in self.marco_campos_entrada.winfo_children():
            if isinstance(widget, ttk.Entry):
                widget.delete(0, "end")
        self.cuadro_texto_resultado.configure(state="normal")
        self.cuadro_texto_resultado.delete("1.0", "end")
        self.cuadro_texto_resultado.configure(state="disabled")
        self.selector_figura.current(0)
        self.actualizar_campos_por_figura()

    # --------------------------- Cálculo POO ---------------------------

    def ejecutar_calculo(self):
        """Valida entradas, crea la figura POO y muestra resultados. Maneja errores con messagebox."""
        figura = self.selector_figura.get()
        try:
            if figura == "Rectángulo":
                base = self.obtener_valor_decimal(self.entrada_base_rectangulo, "Base del rectángulo")
                altura = self.obtener_valor_decimal(self.entrada_altura_rectangulo, "Altura del rectángulo")
                obj = Rectangulo(base, altura)
                self.mostrar_resultado(obj.area(), obj.perimetro())

            elif figura == "Cuadrado":
                lado = self.obtener_valor_decimal(self.entrada_lado_cuadrado, "Lado del cuadrado")
                obj = Cuadrado(lado)
                self.mostrar_resultado(obj.area(), obj.perimetro())

            elif figura == "Círculo":
                radio = self.obtener_valor_decimal(self.entrada_radio_circulo, "Radio del círculo")
                obj = Circulo(radio)  # valida radio >= 0
                self.mostrar_resultado(obj.area(), obj.perimetro())

            elif figura == "Triángulo":
                base = self.obtener_valor_decimal(self.entrada_base_triangulo, "Base del triángulo")
                altura = self.obtener_valor_decimal(self.entrada_altura_triangulo, "Altura del triángulo")

                # Lados opcionales
                a_txt = self.entrada_lado_a_triangulo.get().strip() if hasattr(self, "entrada_lado_a_triangulo") else ""
                b_txt = self.entrada_lado_b_triangulo.get().strip() if hasattr(self, "entrada_lado_b_triangulo") else ""
                c_txt = self.entrada_lado_c_triangulo.get().strip() if hasattr(self, "entrada_lado_c_triangulo") else ""

                a = self.obtener_valor_decimal(self.entrada_lado_a_triangulo, "Lado A del triángulo") if a_txt else None
                b = self.obtener_valor_decimal(self.entrada_lado_b_triangulo, "Lado B del triángulo") if b_txt else None
                c = self.obtener_valor_decimal(self.entrada_lado_c_triangulo, "Lado C del triángulo") if c_txt else None

                obj = Triangulo(base, altura, a, b, c)
                area = obj.area()
                try:
                    perimetro = obj.perimetro()
                except ValueError:
                    perimetro = None
                self.mostrar_resultado(area, perimetro)

            else:
                self.mostrar_resultado(0.0, None)

        except ValueError as err:
            messagebox.showwarning("Entrada inválida", str(err))

    # ------------------------- Imágenes (opcional) -------------------------

    def cargar_imagen_figura(self, nombre_archivo: str, tamaño=(128, 128)):
        """Carga un PNG de assets/ y lo redimensiona. Devuelve PhotoImage o None si no hay Pillow/archivo."""
        if Image is None or ImageTk is None:
            return None
        ruta = Path(__file__).parent / "assets" / nombre_archivo
        if not ruta.exists():
            return None
        img = Image.open(ruta).convert("RGBA")
        img = img.resize(tamaño, Image.LANCZOS)
        return ImageTk.PhotoImage(img)

    def inicializar_imagenes(self):
        """Cachea imágenes por figura para no recargarlas en cada cambio."""
        self.cache_imagenes = {
            "Rectángulo": self.cargar_imagen_figura("rectangulo.png"),
            "Cuadrado":   self.cargar_imagen_figura("cuadrado.png"),
            "Círculo":    self.cargar_imagen_figura("circulo.png"),
            "Triángulo":  self.cargar_imagen_figura("triangulo.png"),
        }

    def mostrar_imagen_figura(self, nombre_figura: str):
        """Muestra la imagen de la figura o texto de respaldo si no hay imagen."""
        if not hasattr(self, "cache_imagenes"):
            self.inicializar_imagenes()
        img = self.cache_imagenes.get(nombre_figura)
        if img is not None:
            self.etiqueta_imagen_figura.configure(image=img, text="")
            self.etiqueta_imagen_figura.image = img  # evitar que el GC la borre
        else:
            self.etiqueta_imagen_figura.configure(image="", text=f"[{nombre_figura}]")
            self.etiqueta_imagen_figura.image = None


def main():
    """Punto de entrada: crea ventana y lanza el loop de eventos."""
    ventana = tk.Tk()
    app = FormularioFiguras(ventana)
    ventana.name = "ventanaPrincipalFiguras"
    ventana.mainloop()


if __name__ == "__main__":
    main()
