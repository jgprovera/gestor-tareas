ARCHIVO_TAREAS = "tareas.txt"


def agregar_tarea():
    tarea = input("Escribe la nueva tarea: ")

    with open(ARCHIVO_TAREAS, "a") as archivo:
        archivo.write(tarea + "\n")

    print("Tarea agregada correctamente.")


def ver_tareas():
    try:
        with open(ARCHIVO_TAREAS, "r") as archivo:
            tareas = archivo.readlines()

        if len(tareas) == 0:
            print("No hay tareas registradas.")
        else:
            print("\nTareas registradas:")
            for indice, tarea in enumerate(tareas, start=1):
                print(f"{indice}. {tarea.strip()}")

    except FileNotFoundError:
        print("No existe el archivo de tareas todavía.")


def eliminar_tarea():
    try:
        with open(ARCHIVO_TAREAS, "r") as archivo:
            tareas = archivo.readlines()

        if len(tareas) == 0:
            print("No hay tareas para eliminar.")
            return

        print("\nTareas registradas:")
        for indice, tarea in enumerate(tareas, start=1):
            print(f"{indice}. {tarea.strip()}")

        numero = int(input("\nNúmero de tarea a eliminar: "))

        if numero < 1 or numero > len(tareas):
            print("Número de tarea inválido.")
            return

        del tareas[numero - 1]

        with open(ARCHIVO_TAREAS, "w") as archivo:
            archivo.writelines(tareas)

        print("Tarea eliminada correctamente.")

    except FileNotFoundError:
        print("No existe el archivo de tareas todavía.")

    except ValueError:
        print("Debes ingresar un número válido.")


def mostrar_menu():
    print("\nGestor de tareas")
    print("1) Agregar tarea")
    print("2) Ver tareas")
    print("3) Eliminar tarea")
    print("4) Salir")


def main():
    while True:
        mostrar_menu()
        opcion = input("Elige una opción: ")

        if opcion == "1":
            agregar_tarea()

        elif opcion == "2":
            ver_tareas()

        elif opcion == "3":
            eliminar_tarea()

        elif opcion == "4":
            print("Programa finalizado.")
            break

        else:
            print("Opción inválida.")


main()
