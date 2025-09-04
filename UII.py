import tkinter as tk

ventana = tk.Tk()
ventana.title("--Calculadora--")
ventana.geometry("300x200")

etiqueta1 = tk.Label(ventana, text= "Escribe el primer numero")
etiqueta1.pack(pady=5)

entrada1 = tk.Entry(ventana)
entrada1.pack(pady= 5)

etiqueta2 = tk.Label(ventana, text= "Escribe el segundo numero")
etiqueta2.pack(pady=5)

entrada2 = tk.Entry(ventana)
entrada2.pack(pady= 5)

