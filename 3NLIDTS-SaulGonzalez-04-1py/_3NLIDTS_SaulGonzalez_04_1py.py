
import tkinter as tk
from tkinter import ttk, messagebox

def calcular_temps():
   if(tbCelcius.get() or tbFarenheit.get() or tbKelvin.get()):
        try:
            if  (tbCelcius.get()):
                ce=float(tbCelcius.get())
                fa= (ce*9/5)+32
                tbFarenheit.delete(0, tk.END)
                tbFarenheit.insert(0, str(round(fa, 2)))
                ke= ce + 273.15
                tbKelvin.delete(0, tk.END)
                tbKelvin.insert(0, str(round(ke, 2)))
            elif (tbFarenheit.get()):
                fa=float(tbFarenheit.get())
                ce= (fa-32)*5/9
                tbCelcius.delete(0, tk.END)
                tbCelcius.insert(0, str(round(ce, 2)))
                ke= ce + 273.15
                tbKelvin.delete(0, tk.END)
                tbKelvin.insert(0, str(round(ke, 2)))
            elif (tbKelvin.get()):
                ke=float(tbKelvin.get())
                ce= ke - 273.15
                fa= (ce*9/5)+32
                tbCelcius.delete(0, tk.END)
                tbCelcius.insert(0, str(round(ce, 2)))
                tbFarenheit.delete(0, tk.END)
                tbFarenheit.insert(0, str(round(fa, 2)))
        except ValueError:
            messagebox.showerror("❌ Error", "Ingresa un valor válido para el cálculo.")
   else:
        messagebox.showwarning("⚠ Atención", "Escribe al menos un valor para calcular.")

def limpiar():
    tbCelcius.delete(0, tk.END)
    tbFarenheit.delete(0, tk.END)
    tbKelvin.delete(0, tk.END)
    messagebox.showinfo("✔ Listo", "Los campos han sido limpiados.")

# ----------------- Ventana principal -----------------
ventana = tk.Tk()
ventana.title("🌡 Conversor de Temperatura")
ventana.geometry("400x300")
ventana.config(bg="#2c3e50")

# Fuente general
fuente_titulos = ("Segoe UI", 12, "bold")
fuente_texto = ("Segoe UI", 10)

# Frame principal
frame = tk.Frame(ventana, bg="#34495e", bd=10, relief="ridge")
frame.pack(padx=20, pady=20, fill="both", expand=True)

# Etiquetas
lbCelcius = tk.Label(frame, text="Celsius:", bg="#34495e", fg="white", font=fuente_titulos)
lbCelcius.grid(row=1, column=0, padx=10, pady=10, sticky="w")
lbFarenheit = tk.Label(frame, text="Fahrenheit:", bg="#34495e", fg="white", font=fuente_titulos)
lbFarenheit.grid(row=2, column=0, padx=10, pady=10, sticky="w")
lbKelvin = tk.Label(frame, text="Kelvin:", bg="#34495e", fg="white", font=fuente_titulos)
lbKelvin.grid(row=3, column=0, padx=10, pady=10, sticky="w")

# Entradas
estilo = {"font": fuente_texto, "width": 15, "justify": "center"}
tbCelcius = ttk.Entry(frame, **estilo)
tbFarenheit = ttk.Entry(frame, **estilo)
tbKelvin = ttk.Entry(frame, **estilo)

tbCelcius.grid(row=1, column=1, padx=10, pady=10)
tbFarenheit.grid(row=2, column=1, padx=10, pady=10)
tbKelvin.grid(row=3, column=1, padx=10, pady=10)

# Botones
btn_calcular = tk.Button(frame, text="Calcular", command=calcular_temps,
                         bg="#27ae60", fg="white", font=fuente_titulos, relief="flat", width=10)
btn_limpiar = tk.Button(frame, text="Limpiar", command=limpiar,
                        bg="#c0392b", fg="white", font=fuente_titulos, relief="flat", width=10)

btn_calcular.grid(row=4, column=0, padx=10, pady=20)
btn_limpiar.grid(row=4, column=1, padx=10, pady=20)

ventana.mainloop()
