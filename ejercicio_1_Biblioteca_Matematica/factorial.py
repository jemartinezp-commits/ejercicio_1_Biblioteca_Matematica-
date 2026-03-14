def factorial(n):#nombre de la funcion y parametro
    if n < 0:#el factorial de un numero negativo no esta definido, por lo tanto se verifica si el numero es menor que 0
        return "Error: No se puede calcular el factorial de un número negativo."#retorna un mensaje de error si el numero es negativo
    elif n == 0 or n == 1:#el factorial de 0 y 1 es 1, por lo tanto se verifica si el numero es 0 o 1
        return 1#retorna 1 si el numero es 0 o 1
    else:#si el numero es mayor que 1, se calcula el factorial multiplicando todos los numeros desde 2 hasta n
        resultado = 1#inicializa la variable resultado en 1, ya que el factorial de un numero se calcula multiplicando todos los numeros desde 2 hasta n, por lo tanto se inicia con 1 para que no afecte el resultado final
        for i in range(2, n + 1):
            resultado *= i#multiplica el resultado por cada numero desde 2 hasta n, actualizando el valor de resultado en cada iteracion
        return resultado#retorna el resultado del factorial calculado para el numero n ingresado por el usuario
n = int(input("ingresa un numero: "))#pide al usuario que ingrese un numero y lo guarda en la variable n
print(f"el factorial de {n} es: {factorial(n)}")#imprime el resultado del factorial calculado por la funcion factorial para el numero ingresado por el usuario, utilizando una cadena formateada para mostrar el numero y su factorial de manera clara y legible

print("Ejemplos llamando la funcion 3 veces con diferentes valores")
print(factorial(5))#llama a la funcion factorial con el valor 5 y imprime el resultado
print(factorial(0))#llama a la funcion factorial con el valor 0 y imprime el resultado
print(factorial(10))#llama a la funcion factorial con el valor 10 y imprime el resultado