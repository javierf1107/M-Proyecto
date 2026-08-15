# Funcionalidad realizada por Maynnor

presupuesto_actual = None

def registrar_presupuesto():

    global presupuesto_actual

    print("\n===== REGISTRAR NUEVO PRESUPUESTO =====")

    try:

        monto = int(input("Ingrese el nuevo presupuesto: "))

        if monto > 0:

            presupuesto_actual = {
                "presupuesto": monto,
                "gastos": []
            }

            print("Nuevo presupuesto registrado correctamente.")
            print("Presupuesto: C$", monto)

        else:

            print("El presupuesto debe ser mayor que 0.")

    except:

        print("Error: debe ingresar un numero entero.")


def registrar_gastos():

    if presupuesto_actual == None:

        print("\nPrimero debe registrar un presupuesto.")

    else:

        print("\n===== REGISTRAR GASTOS =====")

        try:

            cantidad = int(
                input("¿Cuantos gastos desea registrar?: ")
            )

            if cantidad > 0:

                for i in range(cantidad):

                    print("\nGasto", i + 1)

                    nombre = input("Nombre del gasto: ")
                    monto = int(input("Monto del gasto: "))

                    if monto > 0:

                        gasto = {
                            "nombre": nombre,
                            "monto": monto
                        }

                        presupuesto_actual["gastos"].append(gasto)

                    else:

                        print("El monto debe ser mayor que 0.")

                print("\nGastos registrados correctamente.")

            else:

                print("La cantidad debe ser mayor que 0.")

        except:

            print("Error: debe ingresar datos validos.")


def mostrar_gastos():

    if presupuesto_actual == None:

        print("\nPrimero debe registrar un presupuesto.")

    else:

        gastos = presupuesto_actual["gastos"]

        print("\n===== GASTOS DEL PRESUPUESTO ACTUAL =====")

        if len(gastos) == 0:

            print("No hay gastos registrados.")

        else:

            numero = 1

            for gasto in gastos:

                print(
                    numero,
                    ".",
                    gasto["nombre"],
                    "- C$",
                    gasto["monto"]
                )

                numero = numero + 1

# Funcionalidad realizada por Hanny

def calcular_total():

    total = 0

    for gasto in presupuesto_actual["gastos"]:

        total = total + gasto["monto"]

    return total


def calcular_promedio():

    cantidad = len(presupuesto_actual["gastos"])

    if cantidad == 0:

        return 0

    else:

        total = calcular_total()

        promedio = int(total / cantidad)

        return promedio


def buscar_mayor_gasto():

    if len(presupuesto_actual["gastos"]) == 0:

        return None

    else:

        mayor = presupuesto_actual["gastos"][0]

        for gasto in presupuesto_actual["gastos"]:

            if gasto["monto"] > mayor["monto"]:

                mayor = gasto

        return mayor

# Funcionalidad realizada por Ariel

def mostrar_reporte():

    if presupuesto_actual == None:

        print("\nPrimero debe registrar un presupuesto.")

    else:

        gastos = presupuesto_actual["gastos"]

        print("\n================================")
        print("       REPORTE DE GASTOS")
        print("================================")

        print(
            "Presupuesto: C$",
            presupuesto_actual["presupuesto"]
        )

        if len(gastos) == 0:

            print("No hay gastos registrados.")

        else:

            total = calcular_total()
            promedio = calcular_promedio()
            mayor = buscar_mayor_gasto()

            restante = (
                presupuesto_actual["presupuesto"] - total
            )

            print("Total gastado: C$", total)
            print("Promedio de gastos: C$", promedio)

            print("\nMayor gasto:")
            print("Nombre:", mayor["nombre"])
            print("Monto: C$", mayor["monto"])

            print("\nDinero restante: C$", restante)

            if restante > 0:

                print("Estado: Dentro del presupuesto.")

            elif restante == 0:

                print("Estado: Presupuesto utilizado completamente.")

            else:

                print("Estado: Presupuesto excedido.")


def menu():

    opcion = ""

    while opcion != "0":

        print("\n================================")
        print("   ANALISIS Y CONTROL DE GASTOS")
        print("================================")
        print("1. Registrar nuevo presupuesto")
        print("2. Registrar gastos")
        print("3. Mostrar gastos")
        print("4. Mostrar reporte")
        print("0. Salir")
        print("================================")

        opcion = input("Seleccione una opcion: ")

        if opcion == "1":

            registrar_presupuesto()

        elif opcion == "2":

            registrar_gastos()

        elif opcion == "3":

            mostrar_gastos()

        elif opcion == "4":

            mostrar_reporte()

        elif opcion == "0":

            print("Programa finalizado.")

        else:

            print("Opcion incorrecta. Intente nuevamente.")


if __name__ == "__main__":
    menu()