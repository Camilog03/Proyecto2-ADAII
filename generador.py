class GeneradorMiniZinc:

    # Parte fija del modelo
    MODELO = r"""
    % ================= MODELO (fijo, constante MODELO) =================

    % ---------- PARÁMETROS ----------
    int: N;
    int: M;
    array[1..M] of string: nombres;
    array[1..M] of int: cx;           % xᵢ
    array[1..M] of int: cy;           % yᵢ
    int: W = 2*N*M + 1;               % multiplicador de prioridad

    % ---------- VARIABLES DE DECISIÓN ----------
    var 0..N: x1;                     % posición X del concierto
    var 0..N: x2;                     % posición Y del concierto

    % ---------- VARIABLES AUXILIARES ----------
    array[1..M] of var 0..2*N: d;     % dᵢ: distancia Manhattan de cada ciudad
    var 0..2*N: dmax;                 % distancia de la ciudad más lejana
    var 0..2*N: dmin;                 % distancia de la ciudad más cercana

    % ---------- RESTRICCIONES ----------
    % Distancia Manhattan
    constraint forall(i in 1..M)( d[i] = abs(x1 - cx[i]) + abs(x2 - cy[i]) );

    % No estar en una ciudad
    constraint forall(i in 1..M)( d[i] >= 1 );

    % Mayor y menor distancia
    constraint dmax = max(d);
    constraint dmin = min(d);

    % ---------- FUNCIÓN OBJETIVO ----------
    solve minimize W * (dmax - dmin) + sum(d);

    % ---------- SALIDA ----------
    output ["Concierto en (\(x1), \(x2))\n",
            "Inequidad (dmax - dmin) = \(dmax - dmin)\n",
            "Suma de distancias = \(sum(d))\n",
            "Valor objetivo = \(W * (dmax - dmin) + sum(d))\n"] ++
       ["  " ++ nombres[i] ++ ": \(d[i]) km\n" | i in 1..M];
    """

    def __init__(self, N, ciudades):
        self.N = N
        self.ciudades = list(ciudades)
        self._validar()

    # ---------- VALIDACIÓN ----------
    def _validar(self):
        if not isinstance(self.N, int) or self.N < 0:
            raise ValueError("N debe ser un entero mayor o igual a 0.")
        if len(self.ciudades) == 0:
            raise ValueError("Debe haber al menos una ciudad.")
        for nombre, x, y in self.ciudades:
            if not isinstance(x, int) or not isinstance(y, int):
                raise ValueError(f"Las coordenadas de '{nombre}' deben ser enteras.")
            if not (0 <= x <= self.N and 0 <= y <= self.N):
                raise ValueError(
                    f"La ciudad '{nombre}' ({x}, {y}) está fuera del Valle 0..{self.N}."
                )

    # ---------- DATOS ----------
    def generar_datos(self):
        nombres = ", ".join(f'"{n}"' for n,_,_ in self.ciudades)
        xs = ", ".join(str(x) for _, x, _ in self.ciudades)
        ys = ", ".join(str(y) for _, _, y in self.ciudades)
        return (
            "% ---------- DATOS ----------\n"
            f"N = {self.N};\n"
            f"M = {len(self.ciudades)};\n"
            f"nombres = [{nombres}];\n"
            f"cx = [{xs}];\n"
            f"cy = [{ys}];\n"
        )

    def generar(self):      
        return self.generar_datos() + "\n" + self.MODELO

