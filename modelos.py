from abc import ABC, abstractmethod
import math

class Figura(ABC):

    #Devuelve el area de las figuras
    @abstractmethod
    def area(self) -> float:
        raise NotImplementedError

    #Devuelve el perimetro de las figuras
    @abstractmethod
    def perimetro(self) -> float:
        raise NotImplementedError
    
class Rectangulo(Figura):

    def __init__(self, base: float, altura: float):
        self.base = base
        self.altura = altura

    def area(self) -> float:
        # Fórmula: base * altura
        return self.base * self.altura

    def perimetro(self) -> float:
        # Fórmula: 2 * (base + altura)
        return 2 * (self.base + self.altura)
    
class Cuadrado(Figura):

    def __init__(self, lado: float):
        self.lado = lado

    def area(self) -> float:
        # Fórmula: lado^2
        return self.lado ** 2

    def perimetro(self) -> float:
        # Fórmula: 4 * lado
        return 4 * self.lado
    
class Circulo(Figura):

    def __init__(self, radio: float):
        if radio < 0:
            raise ValueError("El radio no puede ser negativo.")
        self.radio = radio

    def area(self) -> float:
        # Fórmula: π * r^2
        return math.pi * (self.radio ** 2)

    def perimetro(self) -> float:
        # Fórmula: 2 * π * r
        return 2 * math.pi * self.radio
    
class Triangulo(Figura):

    def __init__(self, base: float, altura: float, a: float = None, b: float = None, c: float = None):
        self.base = base
        self.altura = altura
        self.a = a
        self.b = b
        self.c = c

    def area(self) -> float:
        # Fórmula: (base * altura) / 2
        return (self.base * self.altura) / 2

    def perimetro(self) -> float:
        # Solo si los tres lados existen
        if None in (self.a, self.b, self.c):
            raise ValueError("Para calcular el perímetro del triángulo se necesitan los tres lados (a, b, c).")
        return self.a + self.b + self.c
    
    
