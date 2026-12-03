#Ejercicio 1
import math

base=int(input("Introduce la base del rectangulo: "))
altura=int(input("Introduce la altura del rectangulo: "))

perim=base*2+altura*2
area=base*altura
diagonal=math.sqrt(base**2+altura**2)

print("El perimetro es ",perim )
print("El area es ",area)
print("La diagonal es " ,diagonal)

