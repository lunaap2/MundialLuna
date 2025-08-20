import pandas as pd 
import numpy as np

df = pd.DataFrame({ 'Nombre': ['Ana', 'Luis', 'Pedro'], 'Edad': [23, 30, 25] }) 
print(df)

s = pd.Series([10, 20, 30], index=['a', 'b', 'c']) 
print(s)

#NUMPY
# Arreglo de edades (sin nombres)
edades = np.array([15, 22, 30, 17, 19])

# Promedio de edades
promedio = np.mean(edades)
print("Promedio de edad:", promedio)

# Filtrar mayores de edad (>= 18)
mayores = edades[edades >= 18]
print("Mayores de edad:", mayores)


#PANDAS
# Crear un DataFrame con nombres y edades
datos = pd.DataFrame({
    'Nombre': ['Ana', 'Luis', 'Carlos', 'Marta', 'Sofía'],
    'Edad': [15, 22, 30, 17, 19]
})

# Mostrar el DataFrame
print("Datos completos:")
print(datos)

# Promedio de edad
promedio = datos['Edad'].mean()
print("\nPromedio de edad:", promedio)

# Filtrar mayores de edad
mayores = datos[datos['Edad'] >= 18]
print("\nMayores de edad:")
print(mayores)