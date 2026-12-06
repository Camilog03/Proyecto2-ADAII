import csv
import os
import re
import subprocess
import time

from parser import leer_entrada
from generador import GeneradorMiniZinc
from instancias import banco_instancias

MINIZINC = r"C:\Program Files\MiniZinc\minizinc.exe"            # ruta al ejecutable
SOLVERS = ["gecode", "chuffed"]   # ajusta a los que muestre: minizinc --solvers
LIMITE_MS = 60000                 # límite por ejecución (60 s)
CARPETA_MZN = "mzn"
SALIDA_CSV = "resultados.csv"


def ultimo(patron, texto):
    """Devuelve la última coincidencia del patrón (la mejor solución impresa)."""
    encontrados = re.findall(patron, texto)
    return encontrados[-1] if encontrados else ""


def ejecutar(ruta_mzn, solver):
    inicio = time.perf_counter()
    try:
        r = subprocess.run(
            [MINIZINC, "--solver", solver, "--time-limit", str(LIMITE_MS),
             "--statistics", ruta_mzn],
            capture_output=True, text=True, encoding="utf-8",
            timeout=LIMITE_MS / 1000 + 30)
        salida = r.stdout
    except subprocess.TimeoutExpired:
        salida = ""
    return salida, time.perf_counter() - inicio


def analizar(salida):
    if "=====UNSATISFIABLE=====" in salida:
        estado = "sin solucion"
    elif "==========" in salida:
        estado = "optimo"
    elif "----------" in salida:
        estado = "no probado"
    else:
        estado = "sin resultado"
    punto = ultimo(r"Concierto en \((\d+), (\d+)\)", salida) or ("", "")
    return {
        "estado": estado,
        "x": punto[0], "y": punto[1],
        "inequidad": ultimo(r"Inequidad \(dmax - dmin\) = (\d+)", salida),
        "suma": ultimo(r"Suma de distancias = (\d+)", salida),
        "objetivo": ultimo(r"Valor objetivo = (\d+)", salida),
        "solveTime": ultimo(r"solveTime=([\d.]+)", salida),
        "flatTime": ultimo(r"flatTime=([\d.]+)", salida),
        "nodes": ultimo(r"nodes=(\d+)", salida),
        "failures": ultimo(r"failures=(\d+)", salida),
    }


def main():
    os.makedirs(CARPETA_MZN, exist_ok=True)
    columnas = ["instancia", "N", "M", "solver", "estado", "x", "y",
                "inequidad", "suma", "objetivo", "tiempo_total_s", "solveTime_s",
                "flatTime_s", "nodes", "failures"]
    with open(SALIDA_CSV, "w", newline="", encoding="utf-8") as f:
        escritor = csv.writer(f)
        escritor.writerow(columnas)
        for nombre, texto in banco_instancias():
            N, ciudades = leer_entrada(texto)
            ruta = os.path.join(CARPETA_MZN, nombre + ".mzn")
            codigo = GeneradorMiniZinc(N, ciudades).generar()
            with open(ruta, "w", encoding="utf-8") as g:
                g.write(codigo)

            for solver in SOLVERS:
                salida, total = ejecutar(ruta, solver)
                r = analizar(salida)
                escritor.writerow([nombre, N, len(ciudades), solver, r["estado"],
                                   r["x"], r["y"], r["inequidad"], r["suma"],
                                   r["objetivo"], round(total, 3), r["solveTime"],
                                   r["flatTime"], r["nodes"], r["failures"]])
                f.flush()
                print(f"{nombre} [{solver}]: {r['estado']} ({total:.2f} s)")


if __name__ == "__main__":
    main()