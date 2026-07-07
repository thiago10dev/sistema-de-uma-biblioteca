import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
import datetime
import cadastro_multa
import listas
import cadastros


def realizar_backup(db_origem, db_destino):
    try:
        # Conecta ao banco de dados principal (origem)
        conn_origem = sqlite3.connect(db_origem)
        # Conecta (ou cria) o arquivo de backup (destino)
        conn_destino = sqlite3.connect(db_destino)
 
        # Executa o backup
        with conn_destino:
             conn_origem.backup(conn_destino)
        print(f"Backup concluído com sucesso em: {db_destino}")
        messagebox.showinfo(":)", "backup feito com sucesso!")
 
    except sqlite3.Error as e:
        print(f"Erro ao realizar backup: {e}")

    finally:
        conn_origem.close()
        conn_destino.close()
 
data_atual = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
nome_backup = f"./sistema_biblioteca/backup_sistema_{data_atual}.db"
# Use este nome no destino do backup

# Exemplo de uso


# --- MENU PRINCIPAL (ROOT) ---
root= tk.Tk()
root.title("Menu Principal - Sistema de Biblioteca")
root.geometry("400x500")
root.configure(bg="lightgray")

# 1. Criar a barra de menu principal
barra_menu = tk.Menu(root)

# 2. Criar o menus

menu_backup = tk.Menu(barra_menu, tearoff=1)

#botão de backup
menu_backup.add_command(label="realizar backup", command=lambda: realizar_backup('./sistema_biblioteca/banco.db',nome_backup))

#  Adiciona o menu à barra principal

barra_menu.add_cascade(label="Gestão", menu=menu_backup)

# 5. Configurar a janela para usar esta barra de menu
root.config(menu=barra_menu)

tk.Label(root, text="GERENCIADOR BIBLIOTECA", font=("Arial", 14, "bold"),bg="lightgray").pack(pady=30)

# O lambda cria um "adiamento". A função só roda no clique.
btn_cadastros= tk.Button(
    root, 
    text="NOVOS CADASTROS", width=30,height=2,
    command=lambda: cadastros.abrir_opcao_cadastro(root), 
    bg="#e1e1e1"
)
btn_cadastros.pack(pady=10)

btn_consultar = tk.Button(
    root, 
    text="CONSULTAR LISTAS", width=30,height=2,
    command=lambda: listas.abrir_opcao_lista(root), 
    bg="#e1e1e1"
)
btn_consultar.pack(pady=10)



btn_aplicar_multa = tk.Button(root, text="APLICAR MULTA", width=30 , height=2,
                                  command=lambda:cadastro_multa.abrir_aplicar_multa(root), bg ="#e1e1e1")
btn_aplicar_multa.pack(pady=10)


btn_sair = tk.Button(root, text="SAIR", width=25, command=root.quit, fg="white", bg="red")
btn_sair.pack(pady=20)


root.mainloop()
