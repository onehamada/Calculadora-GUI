import tkinter as tk
from tkinter import messagebox

# Função para calcular
def calcular():
    try:
        num1 = float(entry1.get())
        num2 = float(entry2.get())
        op = operacao.get()

        if op == "+":
            resultado = num1 + num2
        elif op == "-":
            resultado = num1 - num2
        elif op == "*":
            resultado = num1 * num2
        elif op == "/":
            if num2 != 0:
                resultado = num1 / num2
            else:
                messagebox.showerror("Erro", "Divisão por zero não é permitida!")
                return
        else:
            messagebox.showerror("Erro", "Operação inválida!")
            return

        label_resultado.config(text=f"Resultado: {resultado}")
    except ValueError:
        messagebox.showerror("Erro", "Digite apenas números!")

# Criar janela principal
janela = tk.Tk()
janela.title("Calculadora Simples")
janela.geometry("300x250")

# Campo de entrada número 1
tk.Label(janela, text="Digite o primeiro número:").pack(pady=5)
entry1 = tk.Entry(janela)
entry1.pack(pady=5)

# Campo de entrada número 2
tk.Label(janela, text="Digite o segundo número:").pack(pady=5)
entry2 = tk.Entry(janela)
entry2.pack(pady=5)

# Escolher operação
tk.Label(janela, text="Escolha a operação:").pack(pady=5)
operacao = tk.StringVar()
operacao.set("+")  # Valor padrão
tk.OptionMenu(janela, operacao, "+", "-", "*", "/").pack(pady=5)

# Botão calcular
tk.Button(janela, text="Calcular", command=calcular).pack(pady=10)

# Resultado
label_resultado = tk.Label(janela, text="Resultado: ")
label_resultado.pack(pady=10)

# Iniciar loop da janela
janela.mainloop()
