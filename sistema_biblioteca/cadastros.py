import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
import cadastro_emprestimo
import categoria_padrao
import cadastro_autor
import cadastro_usuarios
import cadastro_livro



def abrir_opcao_cadastro(root):
    janela_con = tk.Toplevel(root)
    janela_con.title("fazer novos cadastros")
    janela_con.geometry("400x500") 
    janela_con.configure(bg="lightgray")

   
    btn_cadastrar = tk.Button(janela_con , text="CADASTRAR CATEGORIA", width=30, height=2, 
                          command=lambda:categoria_padrao.abrir_cadastro(janela_con ), bg="#e1e1e1")
    btn_cadastrar.pack(pady=10)

    btn_cadastrar_usuario = tk.Button(janela_con , text="CADASTRAR AUTOR", width=30 , height=2,
                                        command=lambda:cadastro_autor.cadastrar_autor(janela_con ), bg ="#e1e1e1")
    btn_cadastrar_usuario.pack(pady=10)

    btn_cadastrar_livro = tk.Button(janela_con , text="CADASTRAR LIVRO", width=30, height=2, 
                                command=lambda:cadastro_livro.abrir_cadastro(janela_con ), bg="#e1e1e1")
    btn_cadastrar_livro.pack(pady=10)


    btn_cadastrar_usuario = tk.Button(janela_con, text="CADASTRAR USUARIO", width=30 , height=2,
                                        command=lambda:cadastro_usuarios.cadastrar_usuarios(janela_con ), bg ="#e1e1e1")
    btn_cadastrar_usuario.pack(pady=10)

    btn_cadastrar_emprestimo = tk.Button(janela_con , text="CADASTRAR EMPRÉSTIMO", width=30 , height=2,
                                        command=lambda:cadastro_emprestimo.abrir_cadastro_emprestimo(janela_con ), bg ="#e1e1e1")
    btn_cadastrar_emprestimo.pack(pady=10)

    tk.Button(janela_con, text="Voltar",width=25, command=janela_con.destroy, bg= "#ff0000",fg="white" ).pack(pady=5)
    
   