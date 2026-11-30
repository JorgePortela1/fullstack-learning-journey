# ==================================================
# EJERCICIO: DATOS CINEMATOGRÁFICOS
# ==================================================

# Supongamos que tienes un conjunto de datos de películas
# que contiene información sobre su título, género,
# duración, año de lanzamiento y calificación.
#
# Quieres analizar estos datos para determinar:
#
# 1. Cuál es el género de película más popular.
# 2. Cuántas películas se lanzaron en cada década.
# 3. Cuál es la duración promedio de cada género de película.

import numpy as np

# Array con datos de películas
# [0]Título, [1]género, [2]duración, [3]año y [4]calificación

peliculas = np.array([
    ['Peli 1', 'Comedia', 120, 1990, 8.5],
    ['Peli 2', 'Acción', 110, 2005, 7.8],
    ['Peli 3', 'Drama', 95, 2010, 6.9],
    ['Peli 4', 'Comedia', 100, 1985, 7.5],
    ['Peli 5', 'Acción', 130, 2015, 8.1],
    ['Peli 6', 'Drama', 115, 2000, 6.7],
    ['Peli 7', 'Comedia', 90, 1995, 8.2],
    ['Peli 8', 'Acción', 105, 2010, 7.4],
    ['Peli 9', 'Drama', 125, 1980, 6.8],
    ['Peli 10', 'Comedia', 95, 2000, 8.0]
])


# Creamos una variable que contenga el numero de peliculas en el array para futuros bucles
num_pelis = len(peliculas)

# [0]Título, [1]género, [2]duración, [3]año y [4]calificación
# Creamos una mejor presentacion en la imprimacion del array
titulo = peliculas[:,0]
genero = peliculas[:,1]
duracion = peliculas[:,2]
ano = peliculas[:,3].astype(float)
calificacion = peliculas[:,4]

for i in range(num_pelis):
	print(f"Titulo: {titulo[i]}, Genero: {genero[i]}, Duración: {duracion[i]}, Año: {ano[i]} y Calificación: {calificacion[i]}")
print("--------------------------------------------------")

# Inicializar las variables para el futuro contador
countComedia = 0
countAccion = 0
countDrama = 0

# Inicializar las listas donde anadir los generos
peliculas_comedia = []
peliculas_accion = []
peliculas_drama = []


print("----------Parte 1----------")
#### 1. Género de película más popular.

for i in range(num_pelis):
	if genero[i] == 'Comedia':
		countComedia = countComedia + 1
		# anadir esta pelicula a un array que contenga las peliculas de comedia
		peliculas_comedia.append(peliculas[i])
	if genero[i] == 'Acción':
		countAccion = countAccion + 1
		# anadir a la lista de pelis de accion
		peliculas_accion.append(peliculas[i])
	if genero[i] == 'Drama':
		countDrama = countDrama + 1
		# anadir a la lista de pelis de drama
		peliculas_drama.append(peliculas[i])

# Imprimir el numero de peliculas de cada genero que se han ido guardando en su variable correspondiente
print(f"La cantidad de peliculas de Comedias son: {countComedia}")
print(f"La cantidad de peliculas de Accion son: {countAccion}")
print(f"La cantidad de peliculas de Drama son: {countDrama}")


# Averiguamos cual es el genero mas repetido, y lo imprimimos
if countComedia > countDrama and countComedia > countAccion:
	print(f"El genero mas popular es Comedia con {countComedia} peliculas")
if countDrama > countAccion and countDrama > countComedia:
	print(f"El genero mas popular es Drama con {countDrama} peliculas")
if countAccion > countComedia and countAccion > countDrama:
	print(f"El genero mas popular es Accion con {countAccion} peliculas")

print("----------------------------")


# Cambiamos las listas de los generos, en arrays de numpy para una mejor visualizacion y control en futuro codigo
peliculas_comedia = np.array(peliculas_comedia)
peliculas_accion = np.array(peliculas_accion)
peliculas_drama = np.array(peliculas_drama)


print("-----")
print(peliculas_comedia)
print("-----")	
print(peliculas_accion)
print("-----")
print(peliculas_drama)	

print("--------------------")
print("----------Parte 2----------")

#### 2. Número de películas lanzadas en cada década.

# Calcular numero de decadas entre el ano mas viejo, y reciente:
masVieja = min(ano)
masReciente = max(ano) 
print(f"{masVieja} // {masReciente}")

# averiguamos el numero de decadas que hay en el rango
num_decadas = (masReciente.astype(float) - masVieja.astype(float)) / 10
cantidad_decadas = np.ceil(num_decadas)

#Imprimimos las decadas donde se ubican las peliculas
for i in range(cantidad_decadas.astype(int)):
	inicio_decada = masVieja
	#print(f"Decada {i+1}: {masVieja} - {masVieja.astype(int) + 9}")
	masVieja = masVieja.astype(int) + 10
	fin_decada = masVieja.astype(int) - 1
	print(f"{inicio_decada}, {fin_decada}")
	for j in range(num_pelis):
		if ano[j] >= inicio_decada and ano[j] <= fin_decada:
			print(f" Peli{j+1} esta dentro de esta decada")


print("--------------------")
print("----------Parte 3----------")
#### 3. Duración promedio de cada género de película.

# Separo las duraciones de las peliculas por genero y las cambio de tipo de dato en una variable
duraciones_comedia = peliculas_comedia[:,2].astype(float)
duraciones_accion = peliculas_accion[:,2].astype(float)
duraciones_drama = peliculas_drama[:,2].astype(float)

# Calculo la media de cada array donde estan todas las duraciones por genero
media_dur_comedia = np.mean(duraciones_comedia)
media_dur_accion = np.mean(duraciones_accion)
media_dur_drama = np.mean(duraciones_drama)

# Imprimo resultados con formato
print(f"La media de duracion de las peliculas de comedia son: {media_dur_comedia}")
print(f"La media de duracion de las peliculas de accion son: {media_dur_accion}")
print(f"La media de duracion de las peliculas de drama son: {media_dur_drama}")
