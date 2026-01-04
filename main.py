# Lista de tareas
from io import open

def agregar_tarea():
    tarea = input("Escribe la nueva tarea: ")
    with open("tareas.txt", "a", encoding="utf-8") as archivo:
        archivo.write(tarea + "\n")
    print("Tarea guardada.\n")

def mostrar_tareas():
    try:
        with open("tareas.txt", "r", encoding="utf-8") as archivo:
            tareas = archivo.readlines()
    except FileNotFoundError:
        print("Aún no hay tareas (no existe tareas.txt).\n")
        return

    if not tareas:
        print("No hay tareas guardadas.\n")
    else:
        print("Lista de tareas:")
        for i, tarea in enumerate(tareas, start=1):
            print(f"{i}. {tarea.strip()}")
        print()

def menu():
    while True:
        print("===== MENÚ TAREAS =====")
        print("1. Agregar nueva tarea")
        print("2. Mostrar todas las tareas")
        print("3. Salir")

        opcion = input("Elige una opción: ")

        if opcion == "1":
            agregar_tarea()
        elif opcion == "2":
            mostrar_tareas()
        elif opcion == "3":
            print("Adiós.")
            break
        else:
            print("Opción no válida.\n")

if __name__ == "__main__":
    menu()
