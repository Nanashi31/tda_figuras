from modelos import Rectangulo, Cuadrado, Circulo, Triangulo

def main():
    r = Rectangulo(5, 3)  
    print("Área del rectángulo:", r.area())      
    print("Perímetro del rectángulo:", r.perimetro())  

    c = Cuadrado(4)
    print("Área cuadrado:", c.area())        
    print("Perímetro cuadrado:", c.perimetro())   

    circ = Circulo(2)
    print("Área círculo:", round(circ.area(), 4))     
    print("Perímetro círculo:", round(circ.perimetro(), 4))  

    t1 = Triangulo(6, 4)  
    print("Área triángulo (base=6, altura=4):", t1.area()) 
    try:
        print("Perímetro triángulo (incompleto):", t1.perimetro())
    except ValueError as e:
        print("Error:", e)

    t2 = Triangulo(6, 4, a=3, b=4, c=5)
    print("Área triángulo:", t2.area())           
    print("Perímetro triángulo:", t2.perimetro()) 

if __name__ == "__main__":
    main()
