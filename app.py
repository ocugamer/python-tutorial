print("Bienvenido a la calculadora Python!")

isActive = "si"
while isActive == "si":
    print("Digite 1, 2, 3 o 4 para realizar una operacion matematica:")
    print("Suma: 1")
    print("Resta: 2")
    print("Multiplicacion: 3")
    print("Division: 4")

    digito = str(input())
    print("Escribe el primer numero: ")
    num_1 = int(input())
    print("Escribe el segundo numero: ")
    num_2 = int(input())

    # Suma
    def sumar(num_1, num_2):
        suma = num_1 + num_2
        print(f"{num_1} + {num_2} = {suma}")

    # Resta
    def restar(num_1, num_2):
        resta = num_1 - num_2
        print(f"{num_1} - {num_2} = {resta}")

    # Multiplicacion
    def multiplicar(num_1, num_2):
        producto = num_1 * num_2
        print(f"{num_1} * {num_2} = {producto}")

# Division
    def dividir(num_1, num_2):
        try:
            cociente = num_1 / num_2
            print(f"{num_1} / {num_2} = {cociente}")
        except ZeroDivisionError:
            print("No se permite dividir por cero (0).")
        except ValueError:
            print("no se puede dividir entre 0.decimal")


    if digito == "1":
        sumar(num_1, num_2)
    elif digito == "2":
        restar(num_1, num_2)
    elif digito == "3":
        multiplicar(num_1, num_2)
    elif digito == "4":
        dividir(num_1, num_2)
    elif not digito == "1" or not digito == "2" or not digito == "3" or not digito == "4":
        print("Por favor digite 1, 2, 3 o 4.")
    
    isActive = str(input("Deseas seguir usando la calculadora? "))

if not isActive == "si":
    print("Gracias por usar la calculadora Python!")
