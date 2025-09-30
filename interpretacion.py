# Interpretación de resultados.


# 1.  Describe brevemente de qué trata el dataset utilizado

#El dataset contiene 200,000 registros de propiedades inmobiliarias 
# en diferentes países y ciudades. Incluye información general como
# el tipo de propiedad, estado de amueblado,
# tamaño en pies cuadrados, año de construcción y número 
# de dueños anteriores.

#También incorpora aspectos financieros (precio, s
# salario del cliente, monto del préstamo, gastos mensuales,
# pago inicial, relación EMI/ingresos) y sociales (índice de satisfacción, 
# calificación del vecindario, conectividad).


# 2. ¿Qué información permite ver el resumen estadístico?

#El describe() muestra:
# Para variables numéricas → conteo, media, desviación estándar, valores mínimo y máximo, y percentiles (25%, 50%, 75%).
# Para variables categóricas → cantidad de valores distintos,
# valor más frecuente y frecuencia.

# Esto permite tener una visión rápida de la distribución de
# los datos, detectar valores atípicos (outliers), identificar
# concentraciones de categorías y evaluar la dispersión de las
# variables.



#3. ¿Qué cambios o tendencias se detectan en la información del dataset?

# El precio de las propiedades presenta mucha variabilidad 
# (la desviación estándar es muy alta), lo que indica presencia
# de casas de lujo que elevan la media.

#El tamaño de las propiedades es más estable, ya que la media
# y la mediana son casi iguales (~3195 vs 3190 sqft).

# En general, se aprecia que hay distribuciones sesgadas 
# en precio y más balanceadas en tamaño.

# La combinación de variables financieras
# (como loan_amount, customer_salary y emi_to_income_ratio) 
# permite detectar patrones de compra dependiendo
# del perfil económico del cliente.


# 4. ¿Qué categorías sobresalen en la comparación y por qué crees que será?

# Tipo de propiedad (property_type): 
# ciertas categorías (como casas) aparecen 
# con más frecuencia que otras, probablemente 
# porque son la forma de vivienda más común.

# Precio (price): sobresalen propiedades 
# con precios extremadamente altos, lo 
# que se explica por ubicaciones exclusivas o 
# propiedades de lujo.

# Número de habitaciones (rooms) y
# baños (bathrooms): la mayoría de registros 
# se concentran en rangos medios (3–4 habitaciones),
# pero también existen casos atípicos con muchas más
# habitaciones, que corresponden a mansiones.


#5. ¿Qué diferencias se observan entre los primeros y últimos registros?

# Los primeros registros muestran ciertas combinaciones
# de precio, tamaño y localización que podrían no coincidir
# con los últimos registros.

# Los últimos registros suelen variar en magnitud de valores,
# lo que sugiere que el dataset no está ordenado 
# cronológicamente, sino por ID o de manera aleatoria.

# La comparación ayuda a verificar si existen 
# de orden, y permite detectar si algunos bloques de
# datos están agrupados por características específicas
# (ejemplo: mismo país o mismo tipo de propiedad).

# f. ¿Qué aportan las medidas estadísticas al análisis del dataset?

# Media → Muestra la tendencia central promedio
# (ej. precio medio).

#Mediana → Indica el valor central, menos 
# sensible a valores extremos; en este caso 
# refleja mejor el “precio típico” que la media.

# Desviación estándar
# → Mide cuánto se dispersan los valores
# respecto a la media; un valor alto
# (como en el precio) indica que existen
# muchas diferencias entre las propiedades, 
# mientras que un valor bajo señala mayor homogeneidad.
