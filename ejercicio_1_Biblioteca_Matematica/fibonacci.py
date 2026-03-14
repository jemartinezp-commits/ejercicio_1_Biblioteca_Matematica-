def retornar_los_primeros_numeros_fibonacci(n):#nombre de la funcion y parametro
    if n <= 0:#si el numero ingresado es menor o igual a 0, no se  ejecuta el codigo
        return []#retorna una lista vacia si el numero ingresado es menor o igual a 0
    elif n == 1:#si el numero ingresado es 1, se retorna una lista con el primer numero de la secuencia de fibonacci, que es 0
        return [0]#retorna una lista con el primer numero de la secuencia de fibonacci, que es 0
    elif n == 2:#si el numero ingresado es 2, se retorna una lista con los dos primeros numeros de la secuencia de fibonacci, que son 0 y 1
        return [0, 1]#retorna una lista con los dos primeros numeros de la secuencia de fibonacci, que son 0 y 1

    fibonacci_sequence = [0, 1]#inicializa la lista fibonacci_sequence con los dos primeros numeros de la secuencia de fibonacci, que son 0 y 1
    for i in range(2, n):#itera desde 2 hasta n-1, ya que los dos primeros numeros de la secuencia de fibonacci ya estan definidos en la lista fibonacci_sequence
        next_number = fibonacci_sequence[i - 1] + fibonacci_sequence[i - 2]#calcula el siguiente numero de la secuencia de fibonacci sumando los dos numeros anteriores en la lista fibonacci_sequence, que son fibonacci_sequence[i - 1] y fibonacci_sequence[i - 2]
        fibonacci_sequence.append(next_number)#agrega el siguiente numero calculado a la lista fibonacci_sequence utilizando el metodo append, que agrega un elemento al final de la lista

    return fibonacci_sequence#retorna la lista fibonacci_sequence, que contiene los primeros n numeros de la secuencia de fibonacci calculados en el ciclo for
n = int(input("ingresa un numero: "))#pide al usuario que ingrese un numero y lo guarda en la variable n
print(f"los primeros {n} numeros de fibonacci son: {retornar_los_primeros_numeros_fibonacci(n)}")#imprime el resultado de la funcion retornar_los_primeros_numeros_fibonacci para el numero ingresado por el usuario, utilizando una cadena formateada para mostrar el numero y la lista de los primeros n numeros de la secuencia de fibonacci de manera clara y legible
print("Ejemplos llamando la funcion 3 veces con diferentes valores")
print(retornar_los_primeros_numeros_fibonacci(10))#llama a la funcion retornar_los_primeros_numeros_fibonacci con el valor 10 y imprime el resultado, que es una lista con los primeros 10 numeros de la secuencia de fibonacci
print(retornar_los_primeros_numeros_fibonacci(15))#llama a la funcion retornar_los_primeros_numeros_fibonacci con el valor 15 y imprime el resultado, que es una lista con los primeros 15 numeros de la secuencia de fibonacci
print(retornar_los_primeros_numeros_fibonacci(20))#llama a la funcion retornar_los_primeros_numeros_fibonacci con el valor 20 y imprime el resultado, que es una lista con los primeros 20 numeros de la secuencia de fibonacci