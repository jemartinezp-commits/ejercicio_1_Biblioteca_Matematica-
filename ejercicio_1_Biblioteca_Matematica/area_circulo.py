def area_circulo(radio): 
    pi = 3.14 #valor de pi
    area = pi * radio **2 #formula para calcular el area del circulo, se eleva al cuadrado el radio y se multiplica por pi
    return area#retorna el area del circulo
radio = int(input("ingresa el radio del circulo: ")) #pide al usuario que ingrese el radio del circulo y lo guarda en la variable radio
resultado = area_circulo(radio)#llama a la funcion area_circulo con el valor del radio ingresado por el usuario y guarda el resultado en la variable resultado
print(f"el area del circulo es: {resultado}")#imprime el resultado del area del circulo calculado por la funcion area_circulo

print("Ejemplos llamando la funcion 3 veces con diferentes valores")
print(area_circulo(5))#llama a la funcion area_circulo con el valor 5 y imprime el resultado
print(area_circulo(10))
print(area_circulo(2.5))