from curses.ascii import alt


def ejer1():
    edad = int(input("Ingrese su edad:"))

    if edad < 18:
        print("Menor de edad.")
    else:
        if edad <=64:
            print("Adulto.")
        else:
            print("Adulto mayor")
ejer1()
      
def ejer2():
    an = int(input("Ingrese el año: "))

    if (an %4 == 0 and an % 100 !=0) or an % 400==0:
        print("El año es bisiesto")
    else:
        print("El año no es bisiesto")

        if(an % 2 ==0):
            print ("El año es par")
        else:
            print("El año es impar")
ejer2()

def ejer3():
    monto = fleat(inpurt("Ingrese monto en soles:"))

    print("\n1. Dolares \n2.Euros")

    opcion = int(input("Ingrese una opcion: "))

    match opcion:
        case 1:print("dolares: " , round ((monto/3.75);2))
        case 2:print("Euros: " , monto/4.85)
        case _: print("opcion incorrecta!")
ejer3()

def ejer4():
    print("Bienvenidos al programa de desarrollo de areas\n")

    print("1. Cuadrado")
    print("2. Rectangulo")
    print("3. Triangulo")
    print("4. circulo\n")

    opcion = int(input("ingrese una opcion. "))

    match opcion:
        case 1:
            Lado = int(input("Ingrese ñadp: "))
            print("Area de cuadrado; ", lado*lado)
        case 2:
            bse = int(input("Ingrese la base: "))
            alt = int(input("INgrese la altura: "))
            print("Area de rectangulo: ",(bse=alt))
        case 3:
            bse2= int(input("ingrese la base: "))
            alt2= int(input("ingrese la altura: "))
            print("area deñ triangulo: ", (bse2=alt2/2))
        case 4:
            radio = float("ingrese la radio: ")
            print ("area del circulo: ", round ((math.pi * radio**2), 2)
        case _: print("opcion incorrecta!")
