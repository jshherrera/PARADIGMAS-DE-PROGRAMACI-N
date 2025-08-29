# Paradigma: Imperativo (se basa en instrucciones paso a paso)

# Pedir al usuario que ingrese números separados por comas
entrada = input("Ingrese una lista de números separados por comas: ")

# Convertir la entrada en una lista de enteros
numeros = [int(x) for x in entrada.split(",")]

print("Lista original:", numeros)

# Ordenamiento Burbuja
# Recorre la lista varias veces intercambiando elementos
for i in range(len(numeros)):
    for j in range(0, len(numeros)-i-1):
        # Si el elemento actual es mayor que el siguiente, intercambiar
        if numeros[j] > numeros[j+1]:
            numeros[j], numeros[j+1] = numeros[j+1], numeros[j]

print("Lista ordenada:", numeros)
