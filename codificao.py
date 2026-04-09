import tkinter as tk
from tkinter import messagebox, ttk
import string


def cifra_cesar(texto, deslocamento, descriptografar=False):
    resultado = ""
    if descriptografar:
        deslocamento = -deslocamento
        
    for char in texto:
        if char.isalpha():
            ascii_offset = 65 if char.isupper() else 97
            novo_char = chr((ord(char) - ascii_offset + deslocamento) % 26 + ascii_offset)
            resultado += novo_char
        else:
            resultado += char
    return resultado

def cifra_monoalfabetica(texto, chave, descriptografar=False):
    chave = chave.lower()
    
    if len(set(chave)) != 26 or not chave.isalpha() or len(chave) != 26:
        raise ValueError("A chave monoalfabética deve conter exatamente as 26 letras únicas do alfabeto.")

    alfabeto_min = string.ascii_lowercase
    alfabeto_mai = string.ascii_uppercase
    chave_mai = chave.upper()

    if descriptografar:
        tabela_traducao = str.maketrans(chave + chave_mai, alfabeto_min + alfabeto_mai)
    else:
        tabela_traducao = str.maketrans(alfabeto_min + alfabeto_mai, chave + chave_mai)

    return texto.translate(tabela_traducao)


def processar_texto():
    texto_entrada = text_input.get("1.0", tk.END).strip()
    algoritmo = combo_algoritmo.get()
    operacao = combo_operacao.get()
    chave_str = entry_chave.get().strip()
    
    if not texto_entrada:
        messagebox.showwarning("Aviso", "Por favor, insira um texto.")
        return

    if not chave_str:
        messagebox.showwarning("Aviso", "Por favor, insira uma chave.")
        return

    is_descriptografar = (operacao == "Descriptografar")
    resultado = ""

    try:
        if algoritmo == "Cifra de César":
            deslocamento = int(chave_str)
            resultado = cifra_cesar(texto_entrada, deslocamento, is_descriptografar)
            
        elif algoritmo == "Cifra Monoalfabética":
            resultado = cifra_monoalfabetica(texto_entrada, chave_str, is_descriptografar)
            
        # Atualiza a caixa de saída
        text_output.delete("1.0", tk.END)
        text_output.insert(tk.END, resultado)
        
    except ValueError as e:
        if algoritmo == "Cifra de César":
            messagebox.showerror("Erro de Chave", "Para a Cifra de César, a chave deve ser um número inteiro.")
        else:
            messagebox.showerror("Erro de Chave", str(e))

root = tk.Tk()
root.title("Sistema de Criptografia")
root.geometry("500x550")
root.configure(padx=20, pady=20)

style = ttk.Style()
style.configure("TLabel", font=("Arial", 10))
style.configure("TButton", font=("Arial", 10, "bold"))



ttk.Label(root, text="Texto:").pack(anchor="w")
text_input = tk.Text(root, height=5, width=50, font=("Arial", 10))
text_input.pack(pady=5)


frame_opcoes = ttk.Frame(root)
frame_opcoes.pack(fill="x", pady=10)

ttk.Label(frame_opcoes, text="Algoritmo:").grid(row=0, column=0, sticky="w", padx=5)
combo_algoritmo = ttk.Combobox(frame_opcoes, values=["Cifra de César", "Cifra Monoalfabética"], state="readonly", width=20)
combo_algoritmo.current(0)
combo_algoritmo.grid(row=0, column=1, padx=5)

ttk.Label(frame_opcoes, text="Operação:").grid(row=1, column=0, sticky="w", padx=5, pady=5)
combo_operacao = ttk.Combobox(frame_opcoes, values=["Criptografar", "Descriptografar"], state="readonly", width=20)
combo_operacao.current(0)
combo_operacao.grid(row=1, column=1, padx=5, pady=5)

frame_chave = ttk.Frame(root)
frame_chave.pack(fill="x", pady=5)

ttk.Label(frame_chave, text="Chave:").grid(row=0, column=0, sticky="w")
entry_chave = ttk.Entry(frame_chave, width=40)
entry_chave.grid(row=0, column=1, padx=10)
ttk.Label(frame_chave, text="(César: número | Mono: 26 letras embaralhadas)", font=("Arial", 8, "italic")).grid(row=1, column=1, sticky="w", padx=10)

btn_executar = ttk.Button(root, text="Executar", command=processar_texto)
btn_executar.pack(pady=15)

ttk.Label(root, text="Resultado:").pack(anchor="w")
text_output = tk.Text(root, height=5, width=50, font=("Arial", 10))
text_output.pack(pady=5)

root.mainloop()