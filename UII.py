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

resultado = tk.Label(ventana, text="Resultado: ")
resultado.pack(pady=5)

def Suma():
    num1 = int(entrada1.get())
    num2 = int(entrada2.get())
    result = num2+num1
    resultado.config(text= f"Resultado: {result}")

def Resta():
    num1 = int(entrada1.get())
    num2 = int(entrada2.get())
    result = num2-num1
    resultado.config(text=f"Resultado: {result}")

def Multiplicacion():
    num1 = int(entrada1.get())
    num2 = int(entrada2.get())
    result = num2*num1
    resultado.config(text=f"Resultado: {result}")

boton_sumar = tk.Button(ventana, text="Sumar", command=Suma)
boton_sumar.pack(pady=5)

boton_restar = tk.Button(ventana, text="Resta", command=Resta)
boton_restar.pack(pady=5)

boton_restar = tk.Button(ventana, text="Multiplicacion", command=Multiplicacion)
boton_restar.pack(pady=5)

ventana.mainloop()