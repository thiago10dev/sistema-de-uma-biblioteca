import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3

tipos_usuarios = ["Professor", "Aluno"] # <--- Variavel para combobox de tipo de usuario para validação sem erro

# --- BANCO DE DADOS ---
def conectar():
    conn = sqlite3.connect("./sistema_biblioteca/banco.db")
    cursor = conn.cursor()
    
    conn.commit()
    return conn

# --- LÓGICA DAS TELAS ---


def cadastrar_usuarios(parent, id_livro=None):
    janela_cad = tk.Toplevel(parent)
    janela_cad.title("Cadastrar usuario")
    janela_cad.geometry("700x600")
    janela_cad.configure(bg="lightgray")
    
    tk.Label(janela_cad, text="Nome completo", font=("Arial", 10),bg="lightgray").pack(pady=10)
    ent_nome = tk.Entry(janela_cad, width=50)
    ent_nome.pack(pady=5)

    tk.Label(janela_cad, text="Telefone", font=("Arial", 10),bg="lightgray").pack(pady=10)
    ent_fone = tk.Entry(janela_cad, width=50)
    ent_fone.pack(pady=5)

    tk.Label(janela_cad, text="Endereço", font=("Arial", 10),bg="lightgray").pack(pady=10)
    ent_endereco = tk.Entry(janela_cad, width=50)
    ent_endereco.pack(pady=5)

    tk.Label(janela_cad, text="Informe o cpf", font=("Arial", 10),bg="lightgray").pack(pady=10)
    ent_cpf = tk.Entry(janela_cad, width=50)
    ent_cpf.pack(pady=5)

    tk.Label(janela_cad, text="Informe o email", font=("Arial", 10),bg="lightgray").pack(pady=10)
    ent_email = tk.Entry(janela_cad, width=50)
    ent_email.pack(pady=5)

# Criei um combobox com o tipo de cliente/usuario e também criei a coluna tipo na tabela.
    tk.Label(janela_cad, text="Informe o tipo de cliente", font=("Arial, 10"),bg="lightgray").pack(pady=10)
    ent_tipo = ttk.Combobox(janela_cad, values=tipos_usuarios, state="readonly")
    ent_tipo.pack(pady=5)
    

    def salvar():
        nome_usuario= ent_nome.get()
        telefone = ent_fone.get()
        endereco = ent_endereco.get()
        cpf = ent_cpf.get()
        email = ent_email.get()
        tipo = ent_tipo.get()
        if not nome_usuario.strip():
            messagebox.showwarning("Aviso", "o nome  não pode estar vazio.")
            return
        elif not telefone.strip():
            messagebox.showwarning("Aviso", "o seu telefone não pode estar vazio.")
            return
        elif not endereco.strip():
            messagebox.showwarning("Aviso", "informe o seu endereço.")
            return
        elif not cpf.strip():
            messagebox.showwarning("Aviso", "informe o seu cpf.")
        elif not email.strip():
            messagebox.showwarning("Aviso", "informe o seu endereço de email.")
            return
        elif not tipo.strip():
            messagebox.showwarning("Aviso", "o tipo de usuário não pode estar vazio.")
            return
        

        conn = conectar()
        cursor = conn.cursor()
        
            # Lógica de Inserção
        cursor.execute("INSERT INTO usuario (nome_usuario,telefone,endereco,cpf,email, tipo) VALUES (?,?,?,?,?,?)", (nome_usuario,telefone,endereco,cpf,email,tipo))
         
            
        conn.commit()
        conn.close()
        messagebox.showinfo("Sucesso", "cadastro feito com sucesso!")
        janela_cad.destroy()

    tk.Button(janela_cad, text="Salvar", command=salvar,  bg="green",fg="white").pack(pady=20)
    tk.Button(janela_cad, text="Voltar", command=janela_cad.destroy, bg= "#ff0000",fg="white" ).pack(pady=5)

    

    