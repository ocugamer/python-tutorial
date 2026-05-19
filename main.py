# import random
# numero_secreto = random.randint(1, 30)
# intentos = 0

# print("Adivina el numero entre 1 y 30")

# while True:
#     try:
#         intento = int(input("Tu intento: "))
#         intentos += 1
        
#         if intento < numero_secreto:
#             print("Muy bajo")
#         elif intento > numero_secreto:
#             print("Muy alto")
#         else:
#             print(f"Correcto! Lo lograste en {intentos} intentos :D")
#             break
#     except ValueError:
#         print("Porfavor, ingresa un numero valido. \n No se permiten letras.")


# isActive = "si"

# while isActive== "si":
#     try:
#         user_result = int(input("digita un numero entre el 0 y 20:  "))
#         if user_result == 20:
#             print("Adivinaste correctamente el numero!")
#         elif user_result < 10:
#             print("Frio")
#         elif user_result > 10:
#             print("Caliente ")
            
#         isActive = str(input("deseas seguir jugando(True/False):  \n"))
#     except   ValueError:
#         print("no se permiten letras 😒😒")
    


# frutas = ["peras" , "manzanas" , "sandias" , "tomates" , "Aguacate"]
# meses = ["enero", "febrero", "marzo", "abril", "mayo", "junio", 
#          "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"]

# for len in frutas: 
#     print(len)

# print("")

# for index, frutas in enumerate(frutas, start=1):
#     print(f"{index}. {frutas}")

# print("")

# for index, meses in enumerate(meses, start=1):
#     print(f"{index}. {meses}")
    

    

# try:
#     user_result = int(input("digita un numero entre el 0 y 20:  "))
#     if user_result == 20:
#         print("Adivinaste correctamente el numero!")
#     elif user_result < 10:
#         print("Frio")
#     elif user_result > 10:
#         print("Caliente")
# except   ValueError:
#     print("no se permiten letras 😒😒")