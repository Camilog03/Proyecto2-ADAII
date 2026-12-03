import tkinter as tk
from tkinter import ttk

from parser import leer_entrada        
from generador import GeneradorMiniZinc


class App:
    def __init__(self, ventana):
        self.ventana = ventana
        ventana.title("Concierto equitativo")

        # 1. Zona de entrada
        tk.Label(ventana, text="Entrada (N, luego M, luego una ciudad por línea):").pack(anchor="w")
        self.entrada = tk.Text(ventana, height=10, width=60)
        self.entrada.pack()

        # 2. Botón solucionar
        tk.Button(ventana, text="Solucionar", command=self.solucionar).pack(pady=5)

        # 3. Mensaje de error (vacío al inicio, en rojo)
        self.mensaje = tk.Label(ventana, text="", fg="red")
        self.mensaje.pack()

        # 4. Tabla de ciudades leídas
        self.tabla = ttk.Treeview(ventana, columns=("nombre", "x", "y"),
                                  show="headings", height=6)
        self.tabla.heading("nombre", text="Nombre")
        self.tabla.heading("x", text="x")
        self.tabla.heading("y", text="y")
        self.tabla.pack()

        # 5. Campo con el código MiniZinc
        tk.Label(ventana, text="Código MiniZinc:").pack(anchor="w")
        self.salida = tk.Text(ventana, height=15, width=60)
        self.salida.pack()

        # 6. Botón copiar
        tk.Button(ventana, text="Copiar código", command=self.copiar).pack(pady=5)

    def solucionar(self):
        self.salida.delete("1.0", "end")
        self.mensaje.config(text="", fg="red")
        self.tabla.delete(*self.tabla.get_children())
        
        texto = self.entrada.get("1.0", "end").strip()

        try:
            N, ciudades = leer_entrada(texto)
            gen = GeneradorMiniZinc(N, ciudades)
            self.salida.insert("1.0", gen.generar())
        except ValueError as error:
            self.mensaje.config(text=str(error))
            return

        for nombre, x, y in ciudades:
            self.tabla.insert("", "end", values=(nombre, x, y))



    def copiar(self):
        codigo = self.salida.get("1.0", "end").strip()
        if not codigo:
            self.mensaje.config(text="Primero pulsa Solucionar.", fg="red")
            return
        self.ventana.clipboard_clear()
        self.ventana.clipboard_append(codigo)
        self.mensaje.config(text="Código copiado", fg="green")

if __name__ == "__main__":
    ventana = tk.Tk()
    App(ventana)
    ventana.mainloop()