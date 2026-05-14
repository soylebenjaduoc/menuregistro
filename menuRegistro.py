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




    if opmenu == 2 :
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