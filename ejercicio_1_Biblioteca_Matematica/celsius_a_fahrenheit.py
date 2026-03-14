def celcius_a_fahrenheit(celsius):#nombre de la funcion y parametro
    fahrenheit = (celsius * 9/5) + 32#formula para convertir de grados Celsius a grados Fahrenheit, se multiplica la temperatura en Celsius por 9/5 y luego se le suma 32
    return fahrenheit#devuelve el resultado de la conversion a grados Fahrenheit

celsius = float(input("ingresa la temperatura en grados Celsius: "))#pide al usuario que ingrese la temperatura en grados Celsius, convierte la entrada a un número de punto flotante y lo guarda en la variable celsius
resultado = celcius_a_fahrenheit(celsius)#llama a la función celcius_a_fahrenheit con el valor de celsius ingresado por el usuario y guarda el resultado en la variable resultado

print(f"{celsius} grados Celsius son equivalentes a {resultado} grados Fahrenheit.")#imprime el resultado de la conversión de grados Celsius a grados Fahrenheit utilizando una cadena formateada para mostrar ambos valores de manera clara y legible

print("Ejemplos llamando la funcion 3 veces con diferentes valores")#imprime un mensaje indicando que se van a mostrar ejemplos llamando a la función celcius_a_fahrenheit con diferentes valores
print(celcius_a_fahrenheit(0))#llama a la función celcius_a_fahrenheit con el valor 0 grados Celsius y imprime el resultado en grados Fahrenheit
print(celcius_a_fahrenheit(100))
print(celcius_a_fahrenheit(37))