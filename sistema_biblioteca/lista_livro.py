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

def abrir_cadastro(parent, id_livro=None):
    janela_cad = tk.Toplevel(parent)
    janela_cad.title("Excluir livro")
    janela_cad.geometry("300x200")
    janela_cad.configure(bg="lightgray")
    
    # Se for EDIÇÃO, preenche o campo com o nome atual
    if id_livro:
        conn = conectar()
        cursor = conn.cursor()
        cursor.execute("SELECT id_livro,nome_livro,status,categoria,autor FROM livro WHERE id_livro = ?", (id_livro,))
        resultado = cursor.fetchone()
       
        conn.close()
    
    def salvar():
        
        if id_livro:
            cursor.execute("DELETE from livro WHERE id_livro= ?", ( id_livro))
            mensagem = "livro excluido com sucesso"
        
        conn.commit()
        conn.close()
        messagebox.showinfo("Sucesso", mensagem)
        janela_cad.destroy()

    tk.Label(janela_cad, text="Deseja excluir este livro?", font=("Arial", 10),bg="lightgray").pack(pady=10)
    tk.Button(janela_cad, text="Excluir", command=salvar, bg= "#ffcc00" ).pack(pady=20)
    tk.Button(janela_cad, text="Cancelar", command=janela_cad.destroy, bg= "#ff0000" ).pack(pady=5)

def abrir_consulta_livro(parent):
    janela_con = tk.Toplevel(parent)
    janela_con.title("Consultar livros")
    janela_con.geometry("1000x800") 
    janela_con.configure(bg="lightgray")

    # 1. Tabela (Treeview)
    colunas = ("ID", "Nome do livro","Status","Categoria","Autor")
    tabela = ttk.Treeview(janela_con, columns=colunas, show="headings")
    tabela.heading("ID", text="ID")
    tabela.heading("Nome do livro", text="Nome do livro")
    tabela.heading("Status", text="Status")
    tabela.heading("Categoria", text="Categoria")
    tabela.heading("Autor", text="Autor")
    tabela.column("ID", width=50, anchor="center")
    tabela.pack(pady=20, padx=10, fill="both", expand=True)

    # 2. Função interna para o botão Editar
    def executar_edicao():
        item_selecionado = tabela.selection()
        
        if not item_selecionado:
            messagebox.showwarning("Aviso", "Por favor, selecione um livro na lista!")
            return

        valores = tabela.item(item_selecionado, "values")
        id_cat = valores[0]

        # Abre a mesma tela de cadastro, mas agora enviando o ID para modo edição
        abrir_cadastro(parent, id_livro=id_cat)
        janela_con.destroy() 

    # 3. Botões de Ação
    frame_botoes = tk.Frame(janela_con)
    frame_botoes.pack(pady=10)

    btn_editar = tk.Button(
        frame_botoes, 
        text="Excluir", 
        command=executar_edicao,
        bg="#ffcc00",
        font=("Arial", 10, "bold"),
        width=20
    )
    btn_editar.pack(side="left", padx=5)

    tk.Button(janela_con, text="Voltar", command=janela_con.destroy, bg= "#ff0000",fg="white",font=("Arial", 10, "bold"),width=20 ).pack(pady=5)

    # 4. Buscar dados iniciais
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM livro")
    for linha in cursor.fetchall():
        tabela.insert("", tk.END, values=linha)
    conn.close()