# from ast import While
from annotated_types import LowerCase
from sympy import false, true


nombre1 = input("¿Cómo se llamará el Jugador 1?: ")
nombre2 = input("¿Cómo se llamará el Jugador 2?: ")

continuar = true

while continuar:
    jugador1 = input("Hola " + nombre1 + " ¿que eliges: piedra, papel o tijeras?: ")
    jugador2 = input("Hola " + nombre2 + " ¿que eliges: piedra, papel o tijeras?: ")

    condicion1 = jugador1.lower() == "piedra" and jugador2.lower() == "tijeras"
    condicion2 = jugador1.lower() == "papel" and jugador2.lower() == "piedra"
    condicion3 = jugador1.lower() == "tijeras" and jugador2.lower() == "papel"

    if jugador1.lower() == jugador2.lower():
        print("¡Ha sido un empate!")
    elif condicion1 or condicion2 or condicion3:
        print("Ha ganado: ", nombre1)
    else:
        print("Ha ganado: ", nombre2)

    respuesta = input("¿Desas jugar nuevamente: ?")

    if respuesta.lower() == "no":
        continuar = false
    
print("¡Hasta pronto!")