#Ejercicio2
nombre=input("Introduce tu nombre: ")
apellido=input("Introduce tu apellido: ")
mayus=nombre.upper() and apellido.upper()
minus=nombre.lower() and apellido.lower()
modificado=nombre.upper(2) and apellido.lower(2)
a=minus.count("a")

print("En mayuculas es", mayus)
print("En minusculas es", minus)
print("Modificado es",modificado)
print("letrasa/A", a)