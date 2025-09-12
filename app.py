# app.py
# Punto de entrada de la app. Por ahora, solo probamos que la capa de modelos se importa bien.

from modelos import Rectangulo, Cuadrado, Circulo, Triangulo

def main():
    r = Rectangulo(5, 3)  # base=5, altura=3
    print("Área del rectángulo:", r.area())         # esperado: 15
    print("Perímetro del rectángulo:", r.perimetro())  # esperado: 16

    c = Cuadrado(4)
    print("Área cuadrado:", c.area())         # 16
    print("Perímetro cuadrado:", c.perimetro())   # 16

    circ = Circulo(2)
    print("Área círculo:", round(circ.area(), 4))        # ~12.5664
    print("Perímetro círculo:", round(circ.perimetro(), 4))  # ~12.5664

    t1 = Triangulo(6, 4)  # solo base y altura
    print("Área triángulo (base=6, altura=4):", t1.area())  # esperado: 12
    try:
        print("Perímetro triángulo (incompleto):", t1.perimetro())
    except ValueError as e:
        print("Error:", e)

    t2 = Triangulo(6, 4, a=3, b=4, c=5)
    print("Área triángulo:", t2.area())           # 12
    print("Perímetro triángulo:", t2.perimetro()) # 12

if __name__ == "__main__":
    main()
