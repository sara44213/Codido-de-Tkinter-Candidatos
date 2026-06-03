import tkinter as tk 
from tkinter import messagebox 
fuente = ("Arial",12)

def limpiar_cuadros():
    entrada_numero1.delete(0, tk.END)
    entrada_numero2.delete(0, tk.END)
    entrada_numero1.focus()

    #crear ventanas
ventana = tk.Tk()
ventana.title("Calculo del IMC")
ventana.geometry("500x400")

mensaje_primero= tk.Label (ventana, text="ingrese un valor numerico ", font= fuente)
mensaje_primero.pack()

etiqueta_primero1 = tk.Label(ventana, text="Ingrese el primer numero ")
etiqueta_primero1.place(x=20, y=50)

entrada_numero1 = tk.Entry(ventana)
entrada_numero1.place(x=250, y=50) #´posiciona el cuadro de texto en 


etiqueta_numero2 = tk.Label(ventana, text="Ingrese el segundo numero ")
etiqueta_numero2.place(x=20, y=100)

entrada_numero2 = tk.Entry(ventana)
entrada_numero2.place(x=250, )

ventana.mainloop() 