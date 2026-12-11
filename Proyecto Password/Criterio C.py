acierto = 0
errores = ""

print("Instrucciones:")
print("La longitud tiene que ser entre 6 y 8 caracteres")
print("La posición 1 tiene que ser un número entre 1 y 5")
print("La posición 2 tiene que ser una letra minúscula")
print("La posición 3 tiene que ser una letra mayúscula")
print("La posición 4 tiene que ser uno de estos símbolos: * _ @")
print("La posición 5 tiene que ser una letra minúscula")
print("La posición 6 tiene que ser un número entre 6 y 9")
print("La posición 7 tiene que ser uno de estos símbolos: & / #")
print("La posición 8 tiene que ser un número menor o igual que 5")

password = input("Introduce una contraseña: ")
longitud = len(password)

if longitud < 6 or longitud > 8:
    print("Error: la contraseña debe tener entre 6 y 8 caracteres")

else:
    if password[0] in "12345":
        acierto += 1
    else:
        errores = errores + " 'Error en el caracter 1'"

    if password[1].islower():
        acierto += 1
    else:
        errores = errores + " 'Error en el caracter 2'"

    if password[2].isupper():
        acierto += 1
    else:
        errores = errores + " 'Error en el caracter 3'"

    if password[3] in "*_@":
        acierto += 1
    else:
        errores = errores + " 'Error en el caracter 4'"

    if password[4].islower():
        acierto += 1
    else:
        errores = errores + " 'Error en el caracter 5'"

    if password[5] in "6789":
        acierto += 1
    else:
        errores = errores + " 'Error en el caracter 6'"

    if longitud >= 7:
        if password[6] in "&/#":
            acierto += 1
        else:
            errores = errores + " 'Error en el caracter 7'"

    if longitud == 8:
        if password[7].isdigit() and int(password[7]) <= 5:
            acierto += 1
        else:
            errores = errores + " 'Error en el caracter 8'"

    if errores == "":
        print("El password es correcto")
    else:
        print("El password no es correcto")
        print("Errores encontrados:")
        print(errores)

    print("Aciertos:", acierto)
