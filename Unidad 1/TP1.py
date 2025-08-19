#Ejercicio 1
print("Hola mundo!")

#Ejecicio 2
nombre = input("Ingrese su nombre: ") 
print(f"Hola {nombre}!")

#Ejercicio 3
nombre = input("Hola! por favor ingrese su nombre:")
apellido = input("Muy bien! ahora por favor el apellido:")
edad = input("Muy bien! cuanto años tienes?")
lugar_de_residencia = input("Y por ultimo, ingrese donde tu ciudad o pueblo")
print(f"mi {nombre} {apellido}, tengo {edad} años y vivo en {lugar_de_residencia}.")

#Ejercicio 4
import math
radio_circulo = float(input("Hola! Por favor, ingresar el radio del círculo: "))
area_circulo = math.pi * (radio_circulo)**2
perimetro_circulo = 2 * math.pi * radio_circulo
print(f"Muy bien! el área del círculo es de {area_circulo} y el perímetro es de {perimetro_circulo}.")

#Ejercicio 5
cantidad_segundos = float(input("Hola!, ingrese por favor la cantidad de segundos a convertir: "))
cantidad_horas = round(cantidad_segundos / 3600, 2)
print(f"Muy bien! el equivalente a {cantidad_segundos} segundos son {cantidad_horas} horas.")

#Ejercicio 6
numero_a_multiplicar = int(input("Hola!, con este programa podra ver las tablas de multiplicacion, ingrese el numero entero: "))
numero_por_0 = numero_a_multiplicar * 0
numero_por_1 = numero_a_multiplicar * 1
numero_por_2 = numero_a_multiplicar * 2
numero_por_3 = numero_a_multiplicar * 3
numero_por_4 = numero_a_multiplicar * 4
numero_por_5 = numero_a_multiplicar * 5
numero_por_6 = numero_a_multiplicar * 6
numero_por_7 = numero_a_multiplicar * 7
numero_por_8 = numero_a_multiplicar * 8
numero_por_9 = numero_a_multiplicar * 9
print(f"""
  {numero_a_multiplicar} x 0 = {numero_por_0}
  {numero_a_multiplicar} x 1 = {numero_por_1}
  {numero_a_multiplicar} x 2 = {numero_por_2}
  {numero_a_multiplicar} x 3 = {numero_por_3}
  {numero_a_multiplicar} x 4 = {numero_por_4}
  {numero_a_multiplicar} x 5 = {numero_por_5}
  {numero_a_multiplicar} x 6 = {numero_por_6}
  {numero_a_multiplicar} x 7 = {numero_por_7}
  {numero_a_multiplicar} x 8 = {numero_por_8}
  {numero_a_multiplicar} x 9 = {numero_por_9}
      """)

#Ejercicio 7
numero_a = float(input("Hola!,por favor ingresar un número distinto de 0: "))
numero_b = float(input("Vuelva por favor a ingresar otro número que sea distinto de 0: "))
suma_a_b = numero_a + numero_b
division_a_b = round(numero_a / numero_b, 2)
multiplicacion_a_b = numero_a * numero_b
resta_a_b = numero_a - numero_b
print(f"""
  Resultado de la suma: {suma_a_b}
  Resultado de la división: {division_a_b}
  Resultado de la multiplicación: {multiplicacion_a_b}
  Resultado de la resta: {resta_a_b}""")

#Ejercicio 8
print("Hola este programa le servira para sacar su IMC")
peso = float(input("ingrese su peso en kilos: "))
altura = float(input("ingrese su altura en metros: "))
imc = round(peso / altura**2, 2)
print(f"Muy bien! Su IMC es de: {imc}.")

#Ejercicio 9
print("Hola, bienvenidos")
temperatura_celsius = float(input("Ingrese, una temperatura en °C: "))
temperatura_fahrenheit = round((9/5)*temperatura_celsius+32, 2)
print(f"{temperatura_celsius} °C es equivalente a {temperatura_fahrenheit} °F.")

#Ejercicio 10
print("Hola!, bienvenidos a promedios")
numero_a = float(input("Ingrese su primer número: "))
numero_b = float(input("Ingrese su segundo número: "))
numero_c = float(input("Ingrese su tercer número: "))
suma_a_b_c = numero_a + numero_b + numero_c
promedio_a_b_c = round(suma_a_b_c/3, 2)
print(f"Muy bien! el promedio de los números es {promedio_a_b_c}.")