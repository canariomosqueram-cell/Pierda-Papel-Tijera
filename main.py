import random
nombre = input("¿ cuál es tu nombre ? ")
print( " Hola,", nombre )
jugar = "si"
while jugar == "si":
   jugador = input(" Elige piedra, papel o tijera: ")
   computadora = random.choice(["piedra","papel", "tijera"])
   print(" La computadora eligió:", computadora)
   if jugador == computadora:
    print("Empante")
   elif jugador == "piedra" and computadora == "tijera":
    print("Ganaste")
   elif jugador == "papel" and computadora == "piedra":
    print("Ganaste")
   elif jugador == "tijera" and computadora == "papel":
    print("Ganaste")
   else: 
    print("Perdiste")
   jugar = input ("Otra vez? si/no: ")
print("Gracias por jugar")
    