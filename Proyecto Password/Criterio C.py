acierto=0
errores=""

print("Instrucciones:")
print("La longitud tiene que ser entre 6 y 8 digitos")
print("La posición 1 tiene que ser un numero entre 1 y 5, ambos incluidos")
print("La posición 2 tiene que ser una letra minuscula")
print("La posición 3 tiene que ser una letra mayuscula")
print("La posición 4 tiene que ser uno de estos simbolos: *._,@")
print("La posición 5 tiene que ser una letra minuscula")
print("La posición 6 tiene que ser un numero entre 6 y 9, ambos incluidos")
print("La posición 7 tiene que ser uno de estos simbolos: &,/,#")
print("La posición 8 tiene que ser un numero menor o igual a cinco")

password=input("Introduce una contraseña: ")
longitud=len(password)

if password[0]in'12345':
    acierto+=1
else:
    errores="'Error en caracter 1' "
if password[1].islower():
    acierto+=1
else:
    errores=errores+ "'Error en caracter 2' "
if password[2].isupper():
    acierto+=1
else:
    errores=errores+ "'Error en caracter 3' "
if password[3] == "*" or "_" or "@":
    acierto+=1
else:
    errores=errores +"'Error en el caracter 4' "
if password[4].islower():
    acierto+=1
else:
    errores=errores+ "'Error en caracter 5' "
if password[5]in'6789':
    acierto+=1
else:
    errores=errores+ "'Error en caracter 6' "
if longitud == 6:
    print("El password es correcto")
elif longitud == 7:
    if password[6] == "&" or "/" or "#":
        acierto+=1
    else:
        errores=errores+ "'Error en el caracter 7' "
elif longitud == 8:
    if int(password[7])<=5:
        acierto+=1
    else:
        errores=errores+ "'Error en caracter 8' "
else:
    print("Introduce una longitud correcta")

print(errores)