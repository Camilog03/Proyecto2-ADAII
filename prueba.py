from parser import leer_entrada
from generador import GeneradorMiniZinc

texto = """12
5
Palmira 2 3
Cali 10 2
Buga 11 0
Tulua 0 3
RioFrio 1 2"""

N, ciudades = leer_entrada(texto)

gen = GeneradorMiniZinc(N, ciudades)

print(gen.generar())
