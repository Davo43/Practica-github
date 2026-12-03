#Ejercicio3
edad=int(input("Introduce tu edad: "))
autorizacion=input("Introduce si tienes autorización (S/N): ")
minus=autorizacion.lower
if edad >14 and edad<18:
    if minus == "n":
        print("No puede participar, no tiene la autorización")
    elif minus == "y" or minus == "s":
        print("Puede participar")
    else:
        print("Introduce una letra que sea y,o,s")
else:
    print("No puede participar, no tiene la edad permitida")
