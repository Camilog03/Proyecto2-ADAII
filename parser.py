def leer_entrada(texto):
    lineas = texto.strip().splitlines()

    if not lineas:
        raise ValueError("El texto está vacío.")

    try:
        N = int(lineas[0])
    except ValueError:
        raise ValueError("Línea 1: N debe ser un entero.")

    if N < 0:
        raise ValueError("Línea 1: N no puede ser negativo.")

    if len(lineas) < 2:
        raise ValueError("Falta la línea 2 con el número de ciudades M.")

    try:
        M = int(lineas[1])
    except ValueError:
        raise ValueError("Línea 2: M debe ser un entero.")

    if M < 1:
        raise ValueError("Línea 2: M debe ser al menos 1.")

    
    ciudades_texto = lineas[2:]

    if len(ciudades_texto) != M:
        raise ValueError(f"Se esperaban {M} ciudades pero hay {len(ciudades_texto)}.")

    ciudades = []
    nombres_vistos = set()

    for i, linea in enumerate(ciudades_texto):
        partes = linea.split()
        numero_linea = i + 3   # las ciudades empiezan en la línea 3 del texto

        if len(partes) != 3:
            raise ValueError(f"Línea {numero_linea}: se esperaban 3 datos (nombre x y).")

        nombre = partes[0]

        if '"' in nombre or "\\" in nombre:
            raise ValueError(f"Línea {numero_linea}: el nombre no puede tener comillas ni barras invertidas.")


        try:
            x = int(partes[1])
        except ValueError:
            raise ValueError(f"Línea {numero_linea}: x debe ser un entero.")

        
        try:
            y = int(partes[2])
        except ValueError:
            raise ValueError(f"Línea {numero_linea}: y debe ser un entero.")


        if x < 0 or x > N:
            raise ValueError(f"Línea {numero_linea}: x debe estar entre 0 y {N}.")

        if y < 0 or y > N:
            raise ValueError(f"Línea {numero_linea}: y debe estar entre 0 y {N}.")


        if nombre in nombres_vistos:
            raise ValueError(f"Línea {numero_linea}: el nombre de la ciudad '{nombre}' ya ha sido usado.")

        nombres_vistos.add(nombre)
        ciudades.append((nombre, x, y))


    return N, ciudades
