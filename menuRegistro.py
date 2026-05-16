usuario1 = None
usuario2 = None
usuario3 = None
contraseña1 = None
contraseña2 = None
contraseña3 = None

menu = True

while menu:
    try: 
        opmenu = int(input("""
1) Iniciar sesión
2) Registrar usuario
3) Salir
Elija una de las opciones: """))
    except ValueError :
        print ("Error: Debe ingresar un número.")

    if opmenu == 1 :
        if usuario1 == None and usuario2 == None and usuario3 == None :
            print ("Es necesario registrar un usuario antes")
            print ("Volviendo al menú principal")
        else:
            user = input("Ingrese su nombre de usuario: ")
            pw = input("Ingrese su contraseña: ")

            if user == usuario1 and pw == contraseña1 or user == usuario2 and pw == contraseña2 or user == usuario3 and pw == contraseña3:
                submenu = True
                while submenu :
                    try :
                        opsub = int(input("""
1) Realizar llamada
2) Enviar correo electrónico
3) Cerrar sesión
Elija una de las opciones anteriores -> """))
                    except ValueError :
                        print ("ERROR: Debe ingresar un número")
                    
                    if opsub == 1 :
                        try: 
                            num = int(input("Ingrese el número al que quiere llamar: "))
                            if num >= 900000000 and num <= 999999999:
                                print ("Número válido. Llamando....")
                        except ValueError :
                            print ("ERROR: Debe ingresar un número")
                    elif opsub == 2 :
                        intentocorreo = input ("Ingrese el correo electrónico al que desea escribir: ")
                        arroba = False
                        while arroba == False :
                            for caracter in intentocorreo :
                                if caracter == "@":
                                    arroba = True
                            if arroba == True :
                                correo = intentocorreo 
                                mensaje = input ("Escriba el mensaje que desea mandar: ")
                            else:
                                print ("Correo inválido")
                    elif opsub == 3 :
                        print ("Cerrando sesión...")
                        break
                    else:
                        print ("Debe ingresar una opción válida! (1 al 3)")



    elif opmenu == 2 :
        try:
            if usuario1 == None:
                usuario1 = input("Elija su nombre de usuario: ")
                contraseña1 = input ("Elija su contraseña: ")
            elif usuario2 == None:
                usuario2 = input("Elija su nombre de usuario: ")
                contraseña2 = input ("Elija su contraseña: ")
            elif usuario3 == None:
                usuario3 = input("Elija su nombre de usuario: ")
                contraseña3 = input ("Elija su contraseña: ")
            else:
                print ("No hay cupo para más usuarios :(")
        except ValueError:
            print ("Error: Debe ingresar un número")

    elif opmenu == 3 :
        print ("Terminando programa....")
        break

    else:
        print ("Debe ingresar una opción válida! (1 al 3)")