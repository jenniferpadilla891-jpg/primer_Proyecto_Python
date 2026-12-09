#-----------------------------------------
#Mini Sistema de Servicios Estudiantiles
#----------------------------------------

#registrar estudiante
def registrar_estudiante():

    nombre = input("Ingrese el nombre del estudiante: ")

    nota1 = float(input("Ingrese la primera calificacion: "))
    nota2 = float(input("Ingrese la segunda calificacion: "))
    nota3 = float(input("Ingrese la tercera calificacion: "))

    print("Estudiante registrado correctamente.")

    return nombre, nota1, nota2, nota3


# calcular promedio
def calcular_promedio(nota1, nota2, nota3):

    promedio = (nota1 + nota2 + nota3) / 3

    return promedio


#verificar estado academico
def verificar_estado(promedio):

    if promedio >= 70:
        return "APROBADO"
    else:
        return "REPROBADO"


#mostrar resumen
def mostrar_resumen(nombre, nota1, nota2, nota3, promedio):

    print("\n----- RESUMEN ACADEMICO -----")
    print("Nombre:", nombre)
    print("Primera nota:", nota1)
    print("Segunda nota:", nota2)
    print("Tercera nota:", nota3)
    print("Promedio:", round(promedio, 2))

    estado = verificar_estado(promedio)

    print("Estado academico:", estado)


#Funcion principal
def principal():

    estudiante = ()
    promedio = 0
    registrado = False
    calculado = False

    opcion = 0

    while opcion != 5:

        print("\n===== SERVICIOS ESTUDIANTILES =====")
        print("1. Registrar estudiante")
        print("2. Calcular promedio")
        print("3. Verificar estado academico")
        print("4. Mostrar resumen")
        print("5. Salir")

        opcion = int(input("Seleccione una opcion: "))

        if opcion == 1:

            estudiante = registrar_estudiante()
            registrado = True
            calculado = False

        elif opcion == 2:

            if registrado:

                promedio = calcular_promedio(
                    estudiante[1],
                    estudiante[2],
                    estudiante[3]
                )

                calculado = True

                print("El promedio del estudiante es:", round(promedio))

            else:
                print("Primero debe registrar un estudiante.")

        elif opcion == 3:

            if calculado:

                estado = verificar_estado(promedio)

                print("Estado academico:", estado)

            else:
                print("Primero debe calcular el promedio.")

        elif opcion == 4:

            if calculado:

                mostrar_resumen(
                    estudiante[0],
                    estudiante[1],
                    estudiante[2],
                    estudiante[3],
                    promedio
                )

            else:
                print("Primero debe registrar el estudiante y calcular el promedio.")

        elif opcion == 5:

            print("Gracias por utilizar el sistema.")

        else:

            print("Opcion incorrecta. Intente nuevamente.")

    return "Programa finalizado"


#finalizar
resultado = principal()



