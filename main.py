import tkinter as tk
from tkinter import messagebox

def calcular():
    try:
        # Pega os valores digitados substituindo vírgula por ponto (caso o usuário digite com vírgula)
        val_inicial = entry_inicial.get().replace(',', '.')
        val_final = entry_final.get().replace(',', '.')
        
        km_inicial = float(val_inicial)
        km_final = float(val_final)
        
        if km_final >= km_inicial:
            total = km_final - km_inicial
            label_resultado.config(text=f"Total percorrido:\n{total:.2f} km", fg="#2e7d32") # Verde
        else:
            messagebox.showerror("Erro de Digitação", "A quilometragem final não pode ser menor que a inicial.")
            label_resultado.config(text="")
            
    except ValueError:
        messagebox.showerror("Entrada Inválida", "Por favor, insira apenas números válidos.")
        label_resultado.config(text="")

def resetar():
    entry_inicial.delete(0, tk.END)
    entry_final.delete(0, tk.END)
    label_resultado.config(text="")
    entry_inicial.focus() # Volta o cursor para o primeiro campo

# --- Configuração da Janela Principal ---
root = tk.Tk()
root.title("Calculadora de Quilometragem")
root.geometry("350x300")
root.configure(bg="#f4f4f9") # Fundo claro
root.resizable(False, False) # Tamanho fixo

# --- Estilos de Fonte ---
fonte_titulo = ("Segoe UI", 16, "bold")
fonte_normal = ("Segoe UI", 11)
fonte_resultado = ("Segoe UI", 14, "bold")

# --- Elementos da Interface ---
# Título
label_titulo = tk.Label(root, text="Controle Diário", font=fonte_titulo, bg="#f4f4f9", fg="#333333")
label_titulo.pack(pady=(15, 20))

# Frame para alinhar os campos
frame_campos = tk.Frame(root, bg="#f4f4f9")
frame_campos.pack(padx=30, fill="x")

# KM Inicial
label_inicial = tk.Label(frame_campos, text="KM Inicial:", font=fonte_normal, bg="#f4f4f9")
label_inicial.grid(row=0, column=0, sticky="w", pady=5)
entry_inicial = tk.Entry(frame_campos, font=fonte_normal, width=15, justify="center")
entry_inicial.grid(row=0, column=1, pady=5, padx=10)

# KM Final
label_final = tk.Label(frame_campos, text="KM Final:", font=fonte_normal, bg="#f4f4f9")
label_final.grid(row=1, column=0, sticky="w", pady=5)
entry_final = tk.Entry(frame_campos, font=fonte_normal, width=15, justify="center")
entry_final.grid(row=1, column=1, pady=5, padx=10)

# Frame para Botões
frame_botoes = tk.Frame(root, bg="#f4f4f9")
frame_botoes.pack(pady=20, fill="x", padx=30)

# Botão Calcular
btn_calcular = tk.Button(frame_botoes, text="CALCULAR", font=("Segoe UI", 11, "bold"), 
                         bg="#1976d2", fg="white", activebackground="#1565c0", activeforeground="white",
                         relief="flat", cursor="hand2", command=calcular)
btn_calcular.pack(side="left", fill="x", expand=True, padx=(0, 5), ipady=5)

# Botão Reset
btn_resetar = tk.Button(frame_botoes, text="LIMPAR", font=("Segoe UI", 11, "bold"), 
                        bg="#9e9e9e", fg="white", activebackground="#757575", activeforeground="white",
                        relief="flat", cursor="hand2", command=resetar)
btn_resetar.pack(side="right", fill="x", expand=True, padx=(5, 0), ipady=5)

# Label de Resultado
label_resultado = tk.Label(root, text="", font=fonte_resultado, bg="#f4f4f9")
label_resultado.pack()

# Inicia o programa
root.mainloop()
