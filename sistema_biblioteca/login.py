import tkinter as tk
from tkinter import messagebox
import sqlite3



def conectar():
    conn = sqlite3.connect("./sistema_biblioteca/banco.db")
    cursor = conn.cursor()
    cursor.execute("""""")
    conn.commit()
    return conn

def db_validar_login(usuario, senha):
    conn = conectar()
    cursor = conn.cursor()
    
    # Buscamos um registro que coincida com o usuário E a senha
    cursor.execute("SELECT * FROM usuario_login WHERE login = ? AND senha = ?", (usuario, senha))
    usuario_encontrado = cursor.fetchall()
    conn.close()
    if usuario_encontrado:
        return True
    else:
        return False


def autenticar_dados():
    login = entry_login.get()
    senha = entry_senha.get()
    entrada = db_validar_login(login,senha)
    if entrada:
        messagebox.showinfo(":)", "login feito com sucesso!")
        root.destroy()
        import principal
        
        
    else:
        messagebox.showwarning("Erro", "nome ou senha inválido!")
        


# Criando a janela
root = tk.Tk()
root.title("Tela de login")
root.geometry("320x200")

 
# Configurando o espaçamento interno da janela
root.config(padx=20, pady=20)
 
# --- ELEMENTOS DA TELA ---
 
# Linha 0: Nome
tk.Label(root, text="Ususario:").grid(row=0, column=0, sticky="w", pady=5)
entry_login = tk.Entry(root, width=30, bg="lightgray")
entry_login .grid(row=0, column=1, pady=5)
 
# Linha 1: E-mail
tk.Label(root, text="Senha:").grid(row=1, column=0, sticky="w", pady=5)
entry_senha = tk.Entry(root, width=30, show="*",bg="lightgray")
entry_senha.grid(row=1, column=1, pady=5)
 
# Linha 2: Botão (Ocupando duas colunas)
btn_salvar = tk.Button(root, text="Entrar", bg="green", fg="white",command= autenticar_dados)
btn_salvar.grid(row=2, column=0, columnspan=2, pady=20)

btn_sair=tk.Button(root, text=" Sair ", command=root.destroy, bg= "#ff0000",fg="white" )
btn_sair.grid(row=3, column=0, columnspan=2, pady=5)

root.mainloop()