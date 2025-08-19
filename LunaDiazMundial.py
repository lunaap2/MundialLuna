import pandas as pd


def menu():
    print("1.Introduce el resultado de un partido")
    print("2.Muestra la tabla del Grupo")
    print("3.primero del grupo")
    print("4.Estadisticas")
    print("5.Salir")
    entrada=input("Introduce la opción a Seleccionar: ")
    return entrada

entrada="0"

datos = pd.DataFrame({
    'Pais': ['España', 'Japon', 'Alemania', 'CostaRica'],
    'PJ': [0, 0, 0, 0],
    'PG': [0, 0, 0, 0],
    'PE': [0, 0, 0, 0],
    'PP': [0, 0, 0, 0],
    'GF': [0, 0, 0, 0],
    'GC': [0, 0, 0, 0],
    'GD': [0, 0, 0, 0],
    'P': [0, 0, 0, 0]
})

print("\n",datos)
entrada=menu()
while(entrada != "5"):
    entrada=menu()
    if(entrada=="5"):
        print("Ha sido un honor atenderle saliendo del programa...")
    if(entrada=="1"):
        equipo1=input("Ingresa el equipo 1 del juego terminado: ")
        equipo2=input("Ingresa el equipo 2 del juego terminado: ")
        resultado1=int(input("Ingresa el marcador de goles del equipo 1:"))
        resultado2=int(input("Ingresa el marcador de goles del equipo 2:"))

        if(equipo1=="España"):
            datos.loc[0,"PJ"]+=1

            if(resultado1>resultado2):
                print("Ganador España")
                datos.loc[0,"P"]+=3
            if(resultado1<resultado2):
                print("Perdedor España")
                datos.loc[0,"P"]+=0
            if(resultado1==resultado2):
                print("España Empato")
                datos.loc[0,"P"]+=1

            print("\n",datos)

        if(equipo1=="Japon"):
            datos.loc[1,"PJ"]+=1

            if(resultado1>resultado2):
                print("Ganador Japon")
                datos.loc[1,"P"]+=3
            if(resultado1<resultado2):
                print("Perdedor Japon")
                datos.loc[1,"P"]+=0
            if(resultado1==resultado2):
                print("Japon Empato")
                datos.loc[1,"P"]+=1

            print("\n",datos)

        if(equipo1=="Alemania"):
            datos.loc[2,"PJ"]+=1

            if(resultado1>resultado2):
                print("Ganador Alemania")
                datos.loc[2,"P"]+=3
            if(resultado1<resultado2):
                print("Perdedor Alemania")
                datos.loc[2,"P"]+=0
            if(resultado1==resultado2):
                print("Alemania Empato")
                datos.loc[2,"P"]+=1

            print("\n",datos)

        if(equipo1=="CostaRica"):
            datos.loc[3,"PJ"]+=1

            if(resultado1>resultado2):
                print("Ganador CostaRica")
                datos.loc[3,"P"]+=3
            if(resultado1<resultado2):
                print("Perdedor CostaRica")
                datos.loc[3,"P"]+=0
            if(resultado1==resultado2):
                print("CostaRica Empato")
                datos.loc[3,"P"]+=1

            print("\n",datos)


        if(equipo2=="España"):
            datos.loc[0,"PJ"]+=1

            if(resultado2>resultado1):
                print("Ganador España")
                datos.loc[0,"P"]+=3
            if(resultado2<resultado1):
                print("Perdedor España")
                datos.loc[0,"P"]+=0
            if(resultado2==resultado1):
                print("España Empato")
                datos.loc[0,"P"]+=1

            print("\n",datos)

        if(equipo2=="Japon"):
            datos.loc[1,"PJ"]+=1

            if(resultado2>resultado1):
                print("Ganador Japon")
                datos.loc[1,"P"]+=3
            if(resultado2<resultado1):
                print("Perdedor Japon")
                datos.loc[1,"P"]+=0
            if(resultado2==resultado1):
                print("Japon Empato")
                datos.loc[1,"P"]+=1

            print("\n",datos)

        if(equipo2=="Alemania"):
            datos.loc[2,"PJ"]+=1

            if(resultado2>resultado1):
                print("Ganador Alemania")
                datos.loc[2,"P"]+=3
            if(resultado2<resultado1):
                print("Perdedor Alemania")
                datos.loc[2,"P"]+=0
            if(resultado2==resultado1):
                print("Alemania Empato")
                datos.loc[2,"P"]+=1

            print("\n",datos)

        if(equipo2=="CostaRica"):
            datos.loc[3,"PJ"]+=1

            if(resultado2>resultado1):
                print("Ganador CostaRica")
                datos.loc[3,"P"]+=3
            if(resultado2<resultado1):
                print("Perdedor CostaRica")
                datos.loc[3,"P"]+=0
            if(resultado2==resultado1):
                print("CostaRica Empato")
                datos.loc[3,"P"]+=1

            print("\n",datos)
