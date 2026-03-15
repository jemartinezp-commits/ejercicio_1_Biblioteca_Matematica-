import geometria

# Area del circulo
radio = int(input("Ingresa el radio del circulo: "))
resultado_area = geometria.area_circulo(radio)

print(f"El area del circulo es: {resultado_area}")


# Conversion de temperatura
celsius = float(input("Ingresa la temperatura en grados Celsius: "))
resultado_temp = geometria.celcius_a_fahrenheit(celsius)

print(f"{celsius} grados Celsius son equivalentes a {resultado_temp} grados Fahrenheit.")


# comprobar numero primo
n = int(input("Ingresa un numero: "))
resultado = geometria.es_primo(n)

print(resultado)


# sacar factorial de un numero
n = int(input("Ingresa un numero: "))
print(f"El factorial de {n} es: {geometria.factorial(n)}")


# maximo
numeros = input("Ingresa varios numeros separados por espacio: ")

lista_numeros = list(map(int, numeros.split()))

maximo_encontrado = geometria.retorna_el_maximo_sin_usar_max(lista_numeros)

print(f"El número máximo en la lista es: {maximo_encontrado}")



