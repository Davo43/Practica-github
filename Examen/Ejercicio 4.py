#Ejercicio4
#Para poder introducir un valor aleatorio
import random
numero=random.randint(1,10)
usuario=int(input("Introduce un numero: "))
if  usuario.isnumeric:
    if usuario >= 1 and usuario <= 10:
        if numero == usuario:
            print("Has acertado")
        elif numero < usuario:
            print("El numero secreto es menor")
        else:
            print("El numero secreto es mayor")
    else:
        print("Introduce un numero de rango correcto")
else:
    print("Introduce un numero")