import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3

 

# --- BANCO DE DADOS ---
def conectar():
    conn = sqlite3.connect("./sistema_biblioteca/banco.db")
    cursor = conn.cursor()
    conn.commit()
    return conn

# --- LÓGICA DAS TELAS ---
def cadastrar_autor (parent):
    janela_cad = tk.Toplevel(parent)
    janela_cad.title("Cadastrar autor")
    janela_cad.geometry("350x200")
    janela_cad.configure(bg="lightgray")
    
    tk.Label(janela_cad, text="Nome do autor:", font=("Arial", 10),bg="lightgray").pack(pady=10)
    ent_nome = tk.Entry(janela_cad, width=30)
    ent_nome.pack(pady=5)

    def salvar():
        nome_autor = ent_nome.get()
        if not nome_autor.strip():
            messagebox.showwarning("Aviso", "O nome não pode estar vazio.")

            return
        
        conn = conectar()
        cursor = conn.cursor()

        # Lógica de Inserção
        cursor.execute("INSERT INTO autor (nome_autor) VALUES (?)", (nome_autor,))
        mensagem = "autor cadastrado com sucesso!"
        conn.commit()
        conn.close()
        messagebox.showinfo("Sucesso", mensagem)
        janela_cad.destroy()

   
    
    tk.Button(janela_cad, text="Salvar", command=salvar,  bg="green",fg="white").pack(pady=20)
    tk.Button(janela_cad, text="Voltar", command=janela_cad.destroy, bg= "#ff0000",fg="white" ).pack(pady=5)