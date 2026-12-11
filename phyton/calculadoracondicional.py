print("=========================================")
print("////////////MI CALCULADORA///////////////")
print("=========================================")

while True:
   print("")
   print("¿que deseas realizar?")
   print("1. sumar")
   print("2. restar")
   print("3. multiplicar")
   print("4. dividir")
   print("5. potencia")
   print("6. radicacion")
   print("7. salir")
   print("=======================")
   print("")
   opcion=input("elige una opcion: ")
   print("")
   if opcion == "1":
      num1 = input("ingresa el primer numero: ")
      num1 = int(num1)
      num2 = input("ingresa el segundo numero: ")
      num2 = int(num2)
      print("el resultado es :", num1 + num2)

    elif opcion == "2":
            num1 = input("ingresa el primer numero: ")
            num1 = int(num1)
            num2 = input("ingresa el segundo numero: ")
            num2 = int(num2)
            print("el resultado es:", num1 - num2)


