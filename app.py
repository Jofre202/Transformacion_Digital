def calcular_promedio(lista_numeros):
    """
    Calcula el promedio de una lista de números.

    Parámetros:
    lista_numeros (list): Lista de números.

    Retorna:
    float: Promedio de los números.
    """
    if len(lista_numeros) == 0:
        return 0

    promedio = sum(lista_numeros) / len(lista_numeros)
    return round(promedio, 2)


datos = [85, 90, 78, 92, 88]
resultado = calcular_promedio(datos)
print(" Promedio inteligente:", resultado)