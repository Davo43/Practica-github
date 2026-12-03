acierto=0
errores=""

password="9aA*a8#3"

if int(password[0])>=1 and int(password<=5):
    acierto+=1
else:
    errores="Error en caracter 1"
if password[1].islower():
    acierto+=1
else:
    errores + errores="Error en caracter 2"