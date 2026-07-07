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

def abrir_cadastro(parent, id_autor=None):
    janela_cad = tk.Toplevel(parent)
    janela_cad.title("Excluir autor")
    janela_cad.geometry("300x200")
    janela_cad.configure(bg="lightgray")
    
    # Se for EDIÇÃO, preenche o campo com o nome atual
    if id_autor:
        conn = conectar()
        cursor = conn.cursor()
        cursor.execute("SELECT nome_autor FROM autor WHERE id_autor= ?", ( id_autor,))
        resultado = cursor.fetchone()
        
        conn.close()
    
    def salvar():
        
        if id_autor:
            conn = conectar()
            cursor = conn.cursor()
            cursor.execute("DELETE FROM autor WHERE id_autor = ?", ( id_autor,))
            mensagem = "Autor excluido com sucesso!"
        
        conn.commit()
        conn.close()
        messagebox.showinfo("Sucesso", mensagem)
        janela_cad.destroy()

    tk.Label(janela_cad, text="Deseja excluir este autor?", font=("Arial", 10),bg="lightgray").pack(pady=10)
    tk.Button(janela_cad, text="Excluir", command=salvar, bg= "#ffcc00" ).pack(pady=20)
    tk.Button(janela_cad, text="Cancelar", command=janela_cad.destroy, bg= "#ff0000" ).pack(pady=5)

def abrir_consulta_autor(parent):
    janela_con = tk.Toplevel(parent)
    janela_con.title("Consultar autor")
    janela_con.geometry("500x480") 
    janela_con.configure(bg="lightgray")

    # 1. Tabela (Treeview)
    colunas = ("ID", "Nome do autor")
    tabela = ttk.Treeview(janela_con, columns=colunas, show="headings")
    tabela.heading("ID", text="ID")
    tabela.heading("Nome do autor", text="Nome do autor")
    tabela.column("ID", width=50, anchor="center")
    tabela.pack(pady=20, padx=10, fill="both", expand=True)

    # 2. Função interna para o botão Editar
    def executar_edicao():
        item_selecionado = tabela.selection()
        
        if not item_selecionado:
            messagebox.showwarning("Aviso", "Por favor, selecione uma opção da lista!")
            return

        valores = tabela.item(item_selecionado, "values")
        id_cat = valores[0]

        # Abre a mesma tela de cadastro, mas agora enviando o ID para modo edição
        abrir_cadastro(parent, id_autor=id_cat)
        janela_con.destroy() 

    # 3. Botões de Ação
    frame_botoes = tk.Frame(janela_con)
    frame_botoes.pack(pady=10)

    tk.Button(janela_con, text="Salvar", command=executar_edicao,  bg="#ffcc00",fg="black",font=("Arial", 10, "bold"),width=20).pack(pady=20)
    tk.Button(janela_con, text="Voltar", command=janela_con.destroy, bg= "#ff0000",fg="white",font=("Arial", 10, "bold"),width=20 ).pack(pady=5)
    
    # 4. Buscar dados iniciais
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM autor")
    for linha in cursor.fetchall():
        tabela.insert("", tk.END, values=linha)
    conn.close()