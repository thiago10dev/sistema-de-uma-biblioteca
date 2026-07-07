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
def abrir_cadastro(parent, id_usuario=None):
    janela_cad = tk.Toplevel(parent)
    janela_cad.title("Excluir usuario")
    janela_cad.geometry("300x200")
    janela_cad.configure(bg="lightgray")

    # Se for EDIÇÃO, preenche o campo com o nome atual
    if  id_usuario:
        conn = conectar()
        cursor = conn.cursor()
        cursor.execute("SELECT id_usuario,nome_usuario,endereco,telefone,cpf,email,tipo FROM usuario WHERE id_usuario = ?", ( id_usuario,))
        resultado = cursor.fetchone()
        conn.close()

    def salvar():
        if  id_usuario:
            conn = conectar()
            cursor = conn.cursor()
            cursor.execute("DELETE from usuario WHERE id_usuario= ?", ( id_usuario))
            mensagem = "usuario excluido com sucesso"
        conn.commit()
        conn.close()
        messagebox.showinfo("Sucesso", mensagem)
        janela_cad.destroy()

    tk.Label(janela_cad, text="Deseja excluir este usuario?", font=("Arial", 10),bg="lightgray").pack(pady=10)
    tk.Button(janela_cad, text="Excluir", command=salvar, bg= "#ffcc00" ).pack(pady=20)
    tk.Button(janela_cad, text="Cancelar", command=janela_cad.destroy, bg= "#ff0000" ).pack(pady=5)
    
def abrir_consulta_usuario (parent):
    janela_con = tk.Toplevel(parent)
    janela_con.title("Consultar usuarios")
    janela_con.geometry("1300x800")
    janela_con.configure(bg="lightgray")

    # 1. Tabela (Treeview)
    colunas = ("ID", "Nome do usuario","Endereço","Telefone","Cpf","Email","Tipo")
    tabela = ttk.Treeview(janela_con, columns=colunas, show="headings")
    tabela.heading("ID", text="ID")
    tabela.heading("Nome do usuario", text="Nome do usuario")
    tabela.heading("Endereço", text="Endereço")
    tabela.heading("Telefone", text="Telefone")
    tabela.heading("Cpf", text="Cpf")
    tabela.heading("Email", text="Email")
    tabela.heading("Tipo", text="Tipo")
    tabela.column("ID", width=50, anchor="center")
    tabela.pack(pady=20, padx=10, fill="both", expand=True)

    # 2. Função interna para o botão Editar
    def executar_edicao():
        item_selecionado = tabela.selection()
        if not item_selecionado:
            messagebox.showwarning("Aviso", "Por favor, selecione um usuário na lista!")
            return
        valores = tabela.item(item_selecionado, "values")
        id_usu = valores[0]

        # Abre a mesma tela de cadastro, mas agora enviando o ID para modo edição
        abrir_cadastro(parent,  id_usuario=id_usu)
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
    cursor.execute("SELECT * FROM usuario")
    for linha in cursor.fetchall():
        tabela.insert("", tk.END, values=linha)
    conn.close()