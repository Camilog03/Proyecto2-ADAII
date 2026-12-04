import random

def armar_entrada (N, M, posiciones):
    ciudades = []
    for i in range(M):
            nombre = "C"+ f"{i+1}"
            x = posiciones[i][0]
            y = posiciones[i][1]
            ciudades.append((nombre, x, y))
    
    entrada = f"{N}\n{M}\n" + "\n".join(f"{nombre} {x} {y}" for nombre, x, y in ciudades) + "\n"
    return entrada

# Instancias de prueba
    
def al_azar(N, M, semilla):
    """Genera una entrada de prueba con N y M dados, y M ciudades ubicadas al azar en un Valle de lado N."""

    seed = random.Random(semilla)
    coordenadas_posibles = []

    if M > (N+1) ** 2:
        raise ValueError(f"No caben {M} ciudades distintas en un Valle de lado {N}")

    for i in range(N+1):
        for j in range(N+1):
            coordenadas_posibles.append((i, j))

    coordenadas_seleccionadas = seed.sample(coordenadas_posibles, M)
    return armar_entrada(N, M, coordenadas_seleccionadas)

def en_fila(N, M, semilla):
    """Genera una entrada de prueba con N y M dados, y M ciudades ubicadas en una fila de un Valle de lado N."""

    seed = random.Random(semilla)
    coordenadas_posibles = [(i, N//2) for i in range(N+1)]

    if M > N+1:
        raise ValueError(f"No caben {M} ciudades distintas en una fila de un Valle de lado {N}")

    coordenadas_seleccionadas = seed.sample(coordenadas_posibles, M)
    return armar_entrada(N, M, coordenadas_seleccionadas)

def agrupadas_esquina(N, M, semilla, lado):
    """Genera una entrada de prueba con N y M dados, y M ciudades ubicadas en una esquina de un Valle de lado N."""

    seed = random.Random(semilla)
    coordenadas_posibles = []

    if M > lado**2:
        raise ValueError(f"No caben {M} ciudades distintas en la esquina de lado {lado} del Valle de lado {N}")

    if lado > N+1:
        raise ValueError(f"Se generan coordenadas fuera del Valle de lado {N}")

    for i in range(lado):
        for j in range(lado):
            coordenadas_posibles.append((i, j))

    coordenadas_seleccionadas = seed.sample(coordenadas_posibles, M)
    return armar_entrada(N, M, coordenadas_seleccionadas)

def dos_grupos(N, M, semilla, lado):
    """Genera una entrada de prueba con N y M dados, y M ciudades ubicadas en dos grupos ubicados en esquinas opuestas de un Valle de lado N."""

    seed = random.Random(semilla)
    coordenadas_posibles = []
    esquina1 = []
    esquina2 = []

    if lado > (N+1)//2:
        raise ValueError(f"El lado {lado} es demasiado grande para un Valle de lado {N}")

    if M > 2*((lado)**2):
            raise ValueError(f"No caben {M} ciudades distintas en dos grupos de lado {lado} del Valle de lado {N}")
    

    for i in range(lado):
        for j in range(lado):
            esquina1.append((i, j))

    for i in range(N+1 - lado, N+1):
        for j in range(N+1 - lado, N+1):
            esquina2.append((i, j))

    coordenadas_posibles = esquina1 + esquina2

    coordenadas_seleccionadas = seed.sample(coordenadas_posibles, M)
    return armar_entrada(N, M, coordenadas_seleccionadas)

def grupo_y_ciudad_lejana(N, M, semilla, lado):
    """Genera una entrada de prueba con N y M dados, M -1 ciudades ubicadas en un grupo en una esquina y una ciudad lejana en la esquina opuesta de un Valle de lado N."""

    seed = random.Random(semilla)
    coordenadas_posibles = []

    if M - 1 > lado**2:
            raise ValueError(f"No caben {M} ciudades distintas en un grupo de lado {lado} y una ciudad lejana del Valle de lado {N}")

    if lado > N:
        raise ValueError(f"El grupo incluye (N,N) y esa posición queda repetida")

    for i in range(lado):
            for j in range(lado):
                coordenadas_posibles.append((i, j))

    ciudad_lejana = (N, N)  # Ciudad lejana en la esquina opuesta

    coordenadas_seleccionadas = seed.sample(coordenadas_posibles, M - 1)
    coordenadas_seleccionadas.append(ciudad_lejana)  # Agregar la ciudad lejana al final

    return armar_entrada(N, M, coordenadas_seleccionadas)

CASOS_ESPECIALES = [
    ("M=1 centro",        "10\n1\nA 5 5\n"),
    ("M=1 esquina",       "10\n1\nA 0 0\n"),
    ("M=2 esquinas",      "10\n2\nA 0 0\nB 10 10\n"),
    ("Cuadricula llena",  al_azar(1, 4, 1)),
    ("Casi llena",        al_azar(5, 35, 1)),
    ("N=0",               al_azar(0, 1, 1)),
    ("Ejemplo enunciado", "10\n4\nLaUnion 1 9\nCali 3 9\nTulua 2 7\nSanPedro 1 4\n"),
]

# Instancias generadas con funciones de instancias.py

def banco_instancias():
    banco = []
    # Serie de M: N fijo, varía el número de ciudades
    for M in (5, 10, 20, 40, 80, 160):
        for s in (1, 2, 3):
            banco.append((f"SerieM_N20_M{M}_s{s}", al_azar(20, M, s)))
    # Serie de N: M fijo, varía el tamaño del Valle
    for N in (10, 20, 50, 100, 200, 500):
        for s in (1, 2, 3):
            banco.append((f"SerieN_N{N}_M10_s{s}", al_azar(N, 10, s)))
    # Serie de naturaleza: N=20 y M=20 fijos, varía la disposición
    for s in (1, 2, 3):
        banco.append((f"Nat_agrupadas_s{s}", agrupadas_esquina(20, 20, s, 5)))
        banco.append((f"Nat_fila_s{s}",      en_fila(20, 20, s)))
        banco.append((f"Nat_dosgrupos_s{s}", dos_grupos(20, 20, s, 5)))
        banco.append((f"Nat_lejana_s{s}",    grupo_y_ciudad_lejana(20, 20, s, 5)))
    # Casos especiales
    banco += CASOS_ESPECIALES
    return banco