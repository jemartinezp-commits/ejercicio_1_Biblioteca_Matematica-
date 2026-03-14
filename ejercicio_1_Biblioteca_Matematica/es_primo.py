def es_primo (n):#nombre de la funcion y parametro de entrada
    if n < 2:#un numero primo es un numero natural mayor que 1, por lo tanto si el numero es menor que 2 no es primo
        return False#retorna False si el numero es menor que 2
    for i in range(2, int(n**0.5) + 1):#un numero no es primo si es divisible por algun numero entre 2 y la raiz cuadrada del numero, por lo tanto se itera desde 2 hasta la raiz cuadrada del numero
        if n % i == 0:#si el numero es divisible por algun numero entre 2 y la raiz cuadrada del numero, entonces no es primo
            return False#retorna False si el numero es divisible por algun numero entre 2 y la raiz cuadrada del numero
    return True#devuelve True si el numero es primo, es decir, si no es divisible por ningun numero entre 2 y la raiz cuadrada del numero

n = int(input("ingresa un numero: "))#pide al usuario que ingrese un numero y lo guarda en la variable n
print(es_primo(n))#imprime el resultado de la funcion es_primo con el numero ingresado por el usuario, indicando si el numero es primo o no

print(" Ejemplos llamando la funcion 3 veces con diferentes valores")
print( es_primo(5))#llama a la funcion es_primo con el valor 5 y imprime el resultado
print( es_primo(50))
print( es_primo(99))