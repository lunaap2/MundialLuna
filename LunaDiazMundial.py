import pandas as pd


def menu():
    print("1. Introduce el resultado de un partido")
    print("2. Muestra la tabla del Grupo")
    print("3. Primero del grupo")
    print("4. Estadisticas")
    print("5. Salir")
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

while(entrada != "5"):
    entrada=menu()
    if(entrada=="5"):
        print("Ha sido un honor atenderlo, saliendo del programa...")
    #Punto 1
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


    #Punto 2
    if(entrada=="2"):
        tabla = datos.sort_values(['P','GD','GF'], ascending=False)
        print("\nTabla del grupo")
        print(tabla.to_string(index=False))
        print()

    #Punto 3
    if(entrada=="3"):
        primero = datos.sort_values(['P','GD','GF'], ascending=False).iloc[0]
        print(f"\nPrimero del grupo")
        print(f"Pais: {primero['Pais']}  Puntos: {primero['P']}")
        print(f"PJ:{primero['PJ']} PG:{primero['PG']} PE:{primero['PE']} PP:{primero['PP']}")
        print(f"GF:{primero['GF']} GC:{primero['GC']} GD:{primero['GD']}")
        print()

    #Punto 4 
    elif entrada == "4":
        total_partidos = datos['PJ'].sum() // 2
        total_goles = datos['GF'].sum()
        
        print("\nEstadisticas")
        print(f"Partidos: {total_partidos} | Goles totales: {total_goles}")
        
        if total_partidos == 0:
            print("Sin partidos jugados aún.")
        else:
            print(f"Promedio: {total_goles/total_partidos:.1f} goles/partido")
            #Goles a favor
            max_gf = datos['GF'].max()
            equipos_gf = datos[datos['GF'] == max_gf]['Pais'].tolist()
            print(f"Más goleador: {', '.join(equipos_gf)} ({max_gf})")
            #Mejor defensa
            min_gc = datos['GC'].min()
            equipos_gc = datos[datos['GC'] == min_gc]['Pais'].tolist()
            print(f"Mejor defensa: {', '.join(equipos_gc)} ({min_gc})")
            #Mejor diferencia
            max_gd = datos['GD'].max()
            equipos_gd = datos[datos['GD'] == max_gd]['Pais'].tolist()
            print(f"Mejor diferencia: {', '.join(equipos_gd)} ({max_gd:+d})")
            
            print(f"Resultados: {datos['PG'].sum()}V {datos['PE'].sum()//2}E {datos['PP'].sum()}D")
        print()
    
  










