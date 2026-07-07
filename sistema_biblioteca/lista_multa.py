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
def abrir_cadastro(parent, id_multa=None):
    janela_cad = tk.Toplevel(parent)
    janela_cad.title("Excluir multa")
    janela_cad.geometry("300x200")
    janela_cad.configure(bg="lightgray")

    # Se for EDIÇÃO, preenche o campo com o nome atual
    if id_multa:
        conn = conectar()
        cursor = conn.cursor()
        cursor.execute("SELECT id_multa,nome_usuario,id_emprestimo,valor_multa FROM multa JOIN usuario ON usuario.id_usuario WHERE multa.id_usuario = ?", (id_multa,))
        resultado = cursor.fetchone()
        conn.close()
    def salvar():
        if id_multa:
            conn = conectar()
            cursor = conn.cursor()
            cursor.execute("DELETE from multa WHERE id_multa= ?", ( id_multa))
            mensagem = "multa excluida com sucesso"
        conn.commit()
        conn.close()
        messagebox.showinfo("Sucesso", mensagem)
        janela_cad.destroy()

    tk.Label(janela_cad, text="Deseja excluir esta multa?", font=("Arial", 10),bg="lightgray").pack(pady=10)
    tk.Button(janela_cad, text="Excluir", command=salvar, bg= "#ffcc00" ).pack(pady=20)
    tk.Button(janela_cad, text="Cancelar", command=janela_cad.destroy, bg= "#ff0000" ).pack(pady=5)

def abrir_consulta_multa(parent):
    janela_con = tk.Toplevel(parent)
    janela_con.title("Consultar multas")
    janela_con.geometry("1000x800")
    janela_con.configure(bg="lightgray")

    # 1. Tabela (Treeview)
    colunas = ("ID","id do emprestimo","Nome do usuario","valor da multa")
    tabela = ttk.Treeview(janela_con, columns=colunas, show="headings")
    tabela.heading("ID", text= "ID")
    tabela.heading("id do emprestimo", text="id do emprestimo")
    tabela.heading("Nome do usuario",text="Nome do usuário")
    tabela.heading("valor da multa", text="valor da multa")
    tabela.column("ID", width=50, anchor="center")
    tabela.pack(pady=20, padx=10, fill="both", expand=True)

    # 2. Função interna para o botão Editar
    def executar_edicao():
        item_selecionado = tabela.selection()
        if not item_selecionado:
            messagebox.showwarning("Aviso", "Por favor, selecione uma multa na lista!")
            return
        valores = tabela.item(item_selecionado, "values")
        id_mt = valores[0]

        # Abre a mesma tela de cadastro, mas agora enviando o ID para modo edição
        abrir_cadastro(parent, id_multa=id_mt)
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
    cursor.execute("SELECT * FROM multa")
    for linha in cursor.fetchall():
        tabela.insert("", tk.END, values=linha)
    conn.close()