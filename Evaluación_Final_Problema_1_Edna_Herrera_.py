# Nombre: Edna Rocío Herrera Sánchez
# Grupo: 213022_997
# Curso: Fundamentos de programación 
# Código fuente: autor: Edna Herrera
# Evaluación final - Problema 1  


# Enunciado Problema 1:
# Una matriz almacena datos correspondientes a sesiones de clientes en una plataforma digital, con el siguiente formato por fila:
# [ID del Cliente, Duración de la sesión (en segundos), Número de clics]

# Se requiere desarrollar una herramienta que permita evaluar el nivel de compromiso de cada sesión.
# Requisitos de desarrollo
# Datos iniciales:
# Crear una matriz con al menos 5 sesiones.
# Módulos:
# Implementar una función que calcule la clasificación de compromiso de una sesión a partir de su duración y número de clics.
# Lógica de negocio:
# Clasificar como “Alto” si:
# Duración > 180 segundos y
# Clics > 8
# Clasificar como “Bajo” si:
# Duración < 60 segundos o
# Clics < 3
# o Clasificar como “Medio” en cualquier otro caso.
# Salida:Mostrar un informe que liste el ID del cliente y su clasificación final de compromiso.

# Descripción del programa:
# Este programa analiza las sesiones de los clientes teniendo en
# cuenta la duración y el número de clics realizados.
# Mediante una función, clasifica el nivel de compromiso en
# Alto, Medio o Bajo y genera un informe con los resultados.

# Desarrollo:

# Datos iniciales: matriz con la información de las sesiones.

sesiones = [    
    ["Cliente 1", 240, 12],
    ["Cliente 2", 45, 2],
    ["Cliente 3", 120, 5],
    ["Cliente 4", 200, 10],
    ["Cliente 5", 90, 4],
    ["Cliente 6", 60, 3],
    ["Cliente 7", 180, 8]
]

# Función que determina el nivel de compromiso de cada sesión.
def clasificar_sesion(duracion, clics):
    """
    Clasifica el compromiso de una sesión según su duración y número de clics.
    
    Parámetros:
        duracion: duración de la sesión en segundos.
        clics: número de clics realizados.

    Retorna:
        Una cadena de texto con la clasificación:
        Alto, Bajo o Medio.
    """
   
    if duracion > 180 and clics > 8:
        clasificacion = "Alto"
    elif duracion < 60 or clics < 3:
        clasificacion = "Bajo"
    else:
        clasificacion = "Medio"

    return clasificacion

# Generación del informe con la clasificación de cada cliente.
print("Informe de compromiso de las sesiones:")
print()

for sesion in sesiones:
    duracion = sesion[1]
    clics = sesion[2]

    clasificacion = clasificar_sesion(duracion, clics)
    print(f"{sesion[0]}: {clasificacion}")

