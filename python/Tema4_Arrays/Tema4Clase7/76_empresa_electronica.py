# ==================================================
# EJERCICIO: EMPRESA DE ELECTRÓNICA
# ==================================================

# Supongamos que trabajas en una empresa que fabrica
# dispositivos electrónicos y quieres analizar los datos
# de calidad de los componentes utilizados en la producción
# de dichos dispositivos.
#
# Tienes un conjunto de datos que contiene información sobre:
#
# - Fecha de producción.
# - Tipo de componente.
# - Lote al que pertenece el componente.
# - Puntuación de calidad del componente (entre 0 y 100).
#
# Quieres analizar estos datos para determinar:
#
# 1. Cuál es el tipo de componente con la puntuación
#    de calidad más alta.
# 2. Cuántos componentes se produjeron en cada mes.
# 3. Cuál es la puntuación de calidad promedio de
#    cada tipo de componente.

import numpy as np

# Crear un array con los datos
# Fecha, componente, lote y puntuación de calidad

datos = np.array([
    ['2022-01-01', 'Componente 1', 'Lote A', 80],
    ['2022-01-15', 'Componente 1', 'Lote B', 90],
    ['2022-02-01', 'Componente 2', 'Lote C', 85],
    ['2022-02-15', 'Componente 2', 'Lote D', 95],
    ['2022-03-01', 'Componente 1', 'Lote E', 75],
    ['2022-03-15', 'Componente 2', 'Lote F', 90]
])

# [0]fecha_produccion, [1]tipo_componente, [2]lote, [3]puntuacion

# Separar la base de datos:
fecha_produccion = datos[:,0]
tipo_componente = datos[:,1]
lote = datos[:,2]
puntuacion = datos[:,3].astype(int)

# Comprobacion de extraccion de datos
 #print(fecha_produccion)
 #print(tipo_componente)
 #print(lote)
 #print(puntuacion)

print("---------- Parte 1 ----------")

#### 1. Tipo de componente con la puntuación de calidad más alta.

# Utilizamos la funcion max y creamos la variable donde almacenaremos esta info
puntuacion_alta = max(puntuacion)
print(f"La puntuacion mas alta de los productos electronicos es de: {puntuacion_alta}.")
indice = np.argmax(puntuacion)
print(f"Datos del elemento con puntuacion mas alta es: {datos[indice]}")

print("---------- Parte 2 ----------")

### 2. Número de componentes producidos en cada mes.

# Calcular el tamano del array
size = len(datos)

# inicializar un array para almacenar los meses
meses = np.array([])

# recorrer el array de fecha, y sacar el mes
for i in range(size):
	mes = fecha_produccion[i][5:7]
	meses = np.append(meses, mes)
 # print(meses) # Comprobar si he agrupado los meses en una variable

# ver los unicos y contar las veces que aparece
numeros_meses, veces_meses = np.unique(meses, return_counts=True)
 # print(numeros_meses.astype(int), veces_meses) # Comprobar si el codigo funciona

# Crear el bucle que imprima los resultados esperados
for i in range(3):
	print(f"Para el mes {numeros_meses[i]}, hay un total de {veces_meses[i]} apariciones")

print("---------- Parte 3 ----------")
# 3. Puntuación de calidad promedio de cada tipo de componente.

# Separar los tipos de componentes
componentes_unicos = np.unique(tipo_componente)

# Crear mascaras para agrupar tipos y puntuacion
mascara = tipo_componente == componentes_unicos[0]

# Comprobacion de que la mascara funciona
 #print(mascara)

# Inicializo los arrays donde almacenare las puntuaciones segun tipo
tipo1_puntuacion = ([])
tipo2_puntuacion = ([])	


for i in range(size):
	if mascara[i] == True:
		tipo1_puntuacion = np.append(tipo1_puntuacion, puntuacion[i])
	elif mascara[i] == False:
		tipo2_puntuacion = np.append(tipo2_puntuacion, puntuacion[i] )

print(f"La media de puntuacion de los {componentes_unicos[0]}, es de: {np.mean(tipo1_puntuacion)}")
print(f"La media de puntuacion de los {componentes_unicos[1]}, es de: {np.mean(tipo2_puntuacion)}")
