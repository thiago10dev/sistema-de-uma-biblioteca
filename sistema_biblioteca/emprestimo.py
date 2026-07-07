import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
import datetime
from datetime import date
from datetime import datetime

data_atual=date.today()
data_formatada=data_atual.strftime("%d/%m/%Y")

# --- BANCO DE DADOS ---
def conectar():
    conn = sqlite3.connect("./sistema_biblioteca/banco.db")
    cursor = conn.cursor()
    
    conn.commit()
    return conn

# --- LÓGICA DAS TELAS ---
def obter_livros():
    """Retorna uma lista de tuplas (id, nome) das categorias."""
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT id_livro, nome_livro FROM livro WHERE NOT status = ('Emprestado') ")
    dados = cursor.fetchall()
    conn.close()
    return dados

def obter_usuario():
    """Retorna uma lista de tuplas (id, nome) das categorias."""
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT id_usuario, nome_usuario, tipo FROM usuario") # <--- Adicionei o tipo para a chamada de listar usuarios
    dados = cursor.fetchall()
    conn.close()
    return dados

def obter_tipo_usuario(id_usuario):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT tipo FROM usuario WHERE id_usuario = (?)", id_usuario)
    dados = cursor.fetchone()
    conn.close()
    return dados


def abrir_cadastro_emprestimo(parent,):
    janela_cad = tk.Toplevel(parent)
    janela_cad.title("Cadastrar emprestimo")
    janela_cad.geometry("550x400")
    janela_cad.configure(bg="lightgray")
    
    tk.Label(janela_cad, text="data de devolução", font=("Arial", 10),bg="lightgray").pack(pady=10)
    ent_data = tk.Entry(janela_cad, width=30)
    ent_data.pack(pady=5)

    tk.Label(janela_cad, text="data do emprestimo", font=("Arial", 10),bg="lightgray").pack(pady=10)
    ent_data2 = ttk.Combobox(janela_cad, width=30, values=data_formatada, state="readonly")
    ent_data2.pack(pady=5)

    # Buscamos as categorias do banco
    lista_livros = obter_livros() # Formato: [(1, 'Eletrônicos'), (2, 'Móveis')]
    lista_usuario = obter_usuario()
    # Criamos uma lista apenas com os nomes para exibir no Combobox
    nomes_livros = [c[1] for c in lista_livros]
    nome_usuario = [c[1] for c in lista_usuario]
    tipo_usuario_dict = {u[1]: u[2] for u in lista_usuario}

    tk.Label(janela_cad, text="Selecione o livro:",bg="lightgray").pack(pady=(15, 5))
    
    combo_livro = ttk.Combobox(janela_cad, values=nomes_livros, width=32, state="readonly")
    combo_livro.pack()

    tk.Label(janela_cad, text="Selecione o usuario:",bg="lightgray").pack(pady=(15, 5))
   
    combo_usuario = ttk.Combobox(janela_cad, values=nome_usuario, width=32, state="readonly")
    combo_usuario.pack()

    def salvar():
        nome_livro  = combo_livro.get()
        usuario = combo_usuario.get()
        tipo_usuario = tipo_usuario_dict.get(usuario)
        
        data_devolucao = ent_data.get()
        dt_dev = datetime.strptime(data_devolucao, "%d/%m/%Y")

        dt_for = datetime.strptime(data_formatada, "%d/%m/%Y")

        dias = (dt_dev - dt_for).days

        data_emprestimo = ent_data2.get()

        if tipo_usuario == 'Professor':
            if dias > 30:
                messagebox.showwarning("Aviso","Professor pode pegar livro por no máximo 30 dias.")
                return
        elif tipo_usuario == 'Aluno':
            if dias > 7:
                messagebox.showwarning("Aviso","Aluno pode pegar livro por no máximo 7 dias.")
                return
        else:
            messagebox.showerror("Erro", "Tipo de Usuario inválido.")
            return
        if not data_devolucao.strip():
            messagebox.showwarning("Aviso", "a data de devolução não pode estar vazia.")
            return
        if not data_emprestimo.strip():
            messagebox.showwarning("Aviso", "a data de emprestimo não pode estar vazia.")
            return
        if not nome_livro.strip():
            messagebox.showwarning("Aviso", "selecione um livro.")
            return
        if not usuario.strip():
            messagebox.showwarning("Aviso", "selecione um usuario.")
            return
        
        if data_devolucao == data_formatada:
            messagebox.showwarning("Aviso", "a data de devolução no pode ser igual a de hoje.")
            return
        
        if dt_dev <= dt_for:
            messagebox.showwarning("Aviso", "não pode ser a mesma data.")
            return
        
        conn = conectar()
        cursor = conn.cursor()
        
        
            # Lógica de Inserção
        cursor.execute("INSERT INTO emprestimo (nome_livro,nome_usuario,data_devolucao,data_emprestimo,status_emprestimo) VALUES (?,?,?,?,'Ativo')", (nome_livro,usuario,data_devolucao,data_emprestimo))
        mensagem = "livro cadastrado com sucesso!"
        cursor.execute("UPDATE livro SET status = 'Emprestado' WHERE nome_livro = ?",(nome_livro,))
        
            
        conn.commit()
        conn.close()
        messagebox.showinfo("Sucesso", "emprestimo feito com sucesso!")
        janela_cad.destroy()

    tk.Button(janela_cad, text="Salvar", command=salvar,  bg="green",fg="white").pack(pady=20)
    tk.Button(janela_cad, text="Voltar", command=janela_cad.destroy, bg= "#ff0000",fg="white" ).pack(pady=5)
    

    