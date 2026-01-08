opcion = 1   # variable para controlar el menú

while opcion != 0:
    print("== RESERVA DE VUELOS ==")
    print("1) listar")
    print("2) reservar")
    print("3) modificar")
    print("4) eliminar")
    print("0) salir")

    print("ingrese opcion")
    opcion = int(input())

    match opcion:
        case 1:
            # listar vuelos
            print("== vuelos disponibles ==")
            print("1) Santiago - Concepción")
            print("2) Santiago - Temuco")
            print("3) Santiago - Peñalolén")

        case 2:
            # reservar vuelo
            print("== reservar ==")
            print("ingrese nombre del pasajero")
            nombre = input()

            print("seleccione vuelo")
            print("1) Santiago - Concepción")
            print("2) Santiago - Temuco")
            print("3) Santiago - Peñalolén")

            vuelo = int(input())
            print("reserva guardada!")

        case 3:
            # modificar reserva
            print("== modificar reserva ==")
            print("ingrese nombre del pasajero")
            nombre = input()
            print("ingrese nuevo vuelo")
            vuelo = int(input())
            print("reserva modificada")

        case 4:
            # eliminar reserva
            print("== eliminar reserva ==")
            print("ingrese nombre del pasajero")
            nombre = input()
            print("reserva eliminada")

        case 0:
            # salir del programa
            print("adios, gracias por usar el sistema")

        case _:
            # opción incorrecta
            print("opcion no valida")
