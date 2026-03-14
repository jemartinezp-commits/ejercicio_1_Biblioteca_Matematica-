def retorna_el_maximo_sin_usar_max(lista):
    if not lista:#verifica si la lista está vacía utilizando la función not. Si la lista está vacía, se ejecuta el bloque de código dentro del if.
        return None  # Retorna None si la lista está vacía

    maximo = lista[0]  # Asume que el primer elemento es el máximo

    for numero in lista:#itera a través de cada número en la lista utilizando un bucle for. En cada iteración, el número actual se almacena en la variable numero.
        if numero > maximo:#compara el número actual con el valor almacenado en maximo. Si el número actual es mayor que maximo, se ejecuta el bloque de código dentro del if.
            maximo = numero  # Actualiza el máximo si encuentra un número mayor

    return maximo#devuelve el valor máximo encontrado en la lista después de iterar a través de todos los números.
# Ejemplo de uso
numeros = [3, 7, 2, 9, 5]#define una lista de números llamada numeros con los valores 3, 7, 2, 9 y 5.
maximo_encontrado = retorna_el_maximo_sin_usar_max(numeros)#llama a la función retorna_el_maximo_sin_usar_max con la lista numeros como argumento y almacena el resultado en la variable maximo_encontrado. Esta variable contendrá el número máximo encontrado en la lista numeros.
print(f"El número máximo en la lista es: {maximo_encontrado}")
print("Ejemplos llamando la funcion 3 veces con diferentes valores")
print(retorna_el_maximo_sin_usar_max([1, 2, 3, 4, 5]))#llama a la función retorna_el_maximo_sin_usar_max con una lista de números del 1 al 5 y imprime el resultado, que es el número máximo en esa lista.
print(retorna_el_maximo_sin_usar_max([-10, -5, -3, -1]))
print(retorna_el_maximo_sin_usar_max([100, 50, 200, 150]))