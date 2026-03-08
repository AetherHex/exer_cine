"""
Caso de la vida real

    Una sala de cine pequeña tiene 12 asientos organizados en 3 filas x 4 columnas.
    Se requiere un programa que permita reservar un asiento y luego mostrar el estado de la sala.
Representación

    0 = asiento libre

    1 = asiento reservado

Lo que debe hacer el programa

    Crear una matriz 3x4 llamada asientos.
    Pedir al usuario la fila y la columna del asiento a reservar.
    Marcar el asiento como reservado.
    Mostrar la matriz completa en formato tabla usando bucles anidados.
"""


# Crear una matriz 3x4 llamada asientos.
asientos = []

for i in range(3):
    fila = []
    for j in range(4):
        fila.append(0)
    asientos.append(fila)
        

# Pedir al usuario la fila y la columna del asiento a reservar.

while True:
    print("-"*12)
    print("|CINELANDIA|")
    print("-"*12)
    print("Menu")
    print("1. Escoger asiento")
    print("2. Salir")

    op = input("Escoja la opcion que desee:\n")
    

    if op == "1":
        # Imprimir Asientos
        print("\nAsientos\n")
        print("    0  1  2  3 ───> Columnas") # Aclarcion de indice de columnas
        print("    ─  ─  ─  ─") 

        for i, filas in enumerate(asientos):
            print(i,"|", end=" ")
            for asiento in fila:
                print(asiento, end="  ")
            print()

        # Aclarcion de indice de filas
        print("^")
        print("└── filas\n")

        # Ingreso y validacion de la fila en la que se encuentra el asiento
        while True:
            f = int(input("Escoja la fila en la que se encuentra el asiento que desea:\n"))
            if f <= 2:
                break
            print("Ingrese una fila válida")

        # Ingreso y validacion de la fila en la que se encuentra el asiento
        while True:
            c = int(input("Escoja la columna en la que se encuentra el asiento que desea:\n"))
            if c <= 3:
                break
            print("Ingrese una columna válida\n")

        # Marcar el asiento como reservado.
        asientos[f][c] = 1


        # Mostrar la matriz completa en formato tabla usando bucles anidados.
        print("\nAsientos\n")
        print("    0  1  2  3 ───> Columnas") # Aclarcion de indice de columnas
        print("    ─  ─  ─  ─") 

        for i, filas in enumerate(asientos):
            print(i,"|", end=" ")
            for asiento in fila:
                print(asiento, end="  ")
            print()

        # Aclarcion de indice de filas
        print("^")
        print("└── filas\n")
  

        # Aplastar enter para continuar al menu
        input("Aplaste enter para continuar")
        print()
    if op == "2":
        break
