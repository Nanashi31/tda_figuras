# modelos.py
# Capa de lógica: aquí viven las figuras (POO).
from abc import ABC, abstractmethod
import math

class Figura(ABC):
    """
    Contrato común para cualquier figura geométrica.
    Obliga a implementar area() y perimetro() en las subclases.
    """

    @abstractmethod
    def area(self) -> float:
        """Devuelve el área de la figura."""
        raise NotImplementedError

    @abstractmethod
    def perimetro(self) -> float:
        """Devuelve el perímetro (o longitud de borde) de la figura."""
        raise NotImplementedError
    
class Rectangulo(Figura):
    """
    Representa un rectángulo definido por su base y su altura.
    Hereda de Figura e implementa area() y perimetro().
    """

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
    """
    Representa un cuadrado definido por un solo lado.
    Hereda de Figura e implementa area() y perimetro().
    """

    def __init__(self, lado: float):
        self.lado = lado

    def area(self) -> float:
        # Fórmula: lado^2
        return self.lado ** 2

    def perimetro(self) -> float:
        # Fórmula: 4 * lado
        return 4 * self.lado
    
class Circulo(Figura):
    """
    Representa un círculo definido por su radio.
    """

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
    """
    Representa un triángulo.
    - Para área: requiere base y altura.
    - Para perímetro: requiere los tres lados (a, b, c).
    """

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
    
    
