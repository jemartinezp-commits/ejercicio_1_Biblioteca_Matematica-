def area_circulo(radio):
    pi = 3.14  
    area = pi * radio ** 2  
    return area  


def celcius_a_fahrenheit(celsius): 
    fahrenheit = (celsius * 9/5) + 32  
    return fahrenheit  


def es_primo(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True


def factorial(n):
    if n < 0:
        return "Error: No se puede calcular el factorial de un número negativo."
    elif n == 0 or n == 1:
        return 1
    else:
        resultado = 1
        for i in range(2, n + 1):
            resultado *= i
        return resultado
    


def retornar_los_primeros_numeros_fibonacci(n):
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    elif n == 2:
        return [0, 1]

    fibonacci_sequence = [0, 1]
    for i in range(2, n):
        next_number = fibonacci_sequence[i - 1] + fibonacci_sequence[i - 2]
        fibonacci_sequence.append(next_number)

    return fibonacci_sequence


def retorna_el_maximo_sin_usar_max(lista):
    if not lista:
        return None

    maximo = lista[0] 

    for numero in lista:
        if numero > maximo:
            maximo = numero 

    return maximo

