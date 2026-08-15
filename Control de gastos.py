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
