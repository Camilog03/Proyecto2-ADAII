from parser import leer_entrada
#N = Es un entero positivo que representa el tamaño del escenario 
#M = Es un entero positivo que representa el número de ciudades 
# Cada caso: (nombre, texto de entrada)
# \n significa "salto de línea" (lo que sería presionar Enter en la GUI)
CASOS = [
    ("Caso base",
     "12\n5\nPalmira 2 3\nCali 10 2\nBuga 11 0\nTulua 0 3\nRioFrio 1 2"),
    ("Esquinas",
     "12\n2\nA 0 0\nB 12 12"),
    ("Sin solución",
     "0\n1\nA 0 0"),
    ("Nombre repetido",
     "12\n2\nCali 1 1\nCali 2 2"),
    ("Nombre con comillas",
     "12\n1\n\"Cali\" 1 1"),
    ("Una ciudad",
     "12\n1\nA 6 6"),
    ("Cuadricula llena",
     "1\n4\nA 0 0\nB 0 1\nC 1 0\nD 1 1"),
    ("Alineadas",
     "1\n4\nA 0 0\nB 0 1\nC 1 0\nD 1 1"),
    ("Agrupadas",
     "12\n4\nA 5 5\nB 5 6\nC 6 5\nD 6 6"),
    ("M no coincide",
     "12\n5\nPalmira 2 3"),
    ("Coordenadas no enteras",
     "12\n1\nPalmira 2.5 3"),
    ("Coordenada fuera del rango",
     "12\n1\nPalmira 13 3"),
    ("linea mal formada",
     "12\n1\nPalmira 2"),
    ("Nombre con barra invertida",
     "12\n1\nCali\\ 1 1"),
]

for nombre, texto in CASOS:
    try:
        N, ciudades = leer_entrada(texto)
        print(f"{nombre}: VÁLIDO -> N={N}, {len(ciudades)} ciudades")
    except ValueError as error:
        print(f"{nombre}: ERROR -> {error}")