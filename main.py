import subprocess
import sys
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def mostrar_menu():
    print()
    print("MENU PRINCIPAL")
    print("1. Ejecutar ejemplo inicial de limpieza")
    print("2. Ejecutar ejercicio 1")
    print("3. Ejecutar ejercicio 2")
    print("4. Ejecutar ejercicio 3")
    print("5. Ejecutar ejercicio 4")
    print("6. Ejecutar ejercicio 5")
    print("7. Ejecutar ejercicio 6")
    print("8. Ejecutar ejercicio 7")
    print("9. Ejecutar ejercicio 8")
    print("10. Ejecutar ejercicio 9")
    print("11. Ejecutar ejercicio 10")
    print("12. Ejecutar ejercicio 11")
    print("13. Ejecutar ejercicio 12")
    print("14. Ejecutar ejercicio 13")
    print("15. Ejecutar ejercicio 14")
    print("16. Ejecutar ejercicio 15")
    print("17. Ejecutar ejercicio 16")
    print("18. Ejecutar ejercicio 17")
    print("19. Ejecutar ejercicio 18")
    print("0. Salir")

def ejecutar_ejercicio(numero):
    nombre_archivo = os.path.join(BASE_DIR, "ejercicios\\ejercicio_" + str(numero).zfill(2) + ".py")
    try:
        subprocess.run([sys.executable, nombre_archivo], check=True)
    except FileNotFoundError:
        print("Error: No se encontro el archivo " + nombre_archivo)
    except subprocess.CalledProcessError as e:
        print("Error al ejecutar el ejercicio: " + str(e))

def ejecutar_ejemplo_inicial():
    nombre_archivo = os.path.join(BASE_DIR, "ejercicios\\ejemplo_inicial.py")
    try:
        subprocess.run([sys.executable, nombre_archivo], check=True)
    except FileNotFoundError:
        print("Error: No se encontro el archivo " + nombre_archivo)
    except subprocess.CalledProcessError as e:
        print("Error al ejecutar el ejemplo: " + str(e))

def main():
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opcion: ")

        if opcion == "0":
            print("Saliendo del programa. Hasta luego!")
            break
        elif opcion == "1":
            ejecutar_ejemplo_inicial()
        elif opcion in ["2", "3", "4", "5", "6", "7", "8", "9", "10",
                        "11", "12", "13", "14", "15", "16", "17", "18", "19"]:
            ejecutar_ejercicio(int(opcion))
        else:
            print("Opcion no valida. Intente de nuevo.")

        input("Presione Enter para continuar...")

if __name__ == "__main__":
    main()