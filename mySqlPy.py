import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
import mysql.connector
import hashlib
from config import DB_NAME, DB_USER, DB_PASSWORD, DB_HOST, TABLE_CLIENTE, TABLE_CARRO, TABLE_MODELO


def hash_password(password):
    return hashlib.sha256(password.encode('utf-8')).hexdigest()


def get_db_connection():
    try:
        if not DB_PASSWORD:
            tk.messagebox.showerror("ERRO DE CONFIGURAÇÃO", 
                                   "Senha do banco de dados não configurada!\n"
                                   "Configure a variável DB_PASSWORD no arquivo config.py ou como variável de ambiente.")
            return None
        
        conexao = mysql.connector.connect(
            host=DB_HOST,
            user=DB_USER,
            password=DB_PASSWORD,
            database=DB_NAME
        )
        return conexao
    except mysql.connector.Error as err:
        msg = f"Erro ao conectar ao BD: {err}"
        tk.messagebox.showerror("ERRO DE CONEXÃO", msg)
        return None


def selectAllRows():
    clearEntries()
    conexao = get_db_connection()
    if not conexao: return

    try:
        cursor = conexao.cursor()
        comandoR = f"SELECT idCliente, nome, email, usuario FROM {TABLE_CLIENTE}"
        cursor.execute(comandoR)
        result = cursor.fetchall()

        for i in tree.get_children():
            tree.delete(i)

        if cursor.rowcount != 0:
            for row in result:
                tree.insert("", tk.END, values=row)
        else:
            tk.messagebox.showinfo(title="Status", message="Nenhum cliente cadastrado.")
        cursor.close()
        conexao.close()
    except mysql.connector.Error as err:
        msg = f"Erro ao ler clientes: {err}"
        tk.messagebox.showerror("ERRO SQL", msg)


def selectRow():
    id_entry.config(state='normal')
    id_entry.delete(0, 'end')
    nm_entry.delete(0, 'end')
    em_entry.delete(0, 'end')
    us_entry.delete(0, 'end')
    pw_entry.delete(0, 'end')
    id_entry.config(state='readonly')

    if len(tree.selection()) > 0:
        selectedItem = tree.selection()[0]
        values = tree.item(selectedItem)['values']

        id_entry.config(state='normal')
        id_entry.insert(0, values[0])
        id_entry.config(state='readonly')

        nm_entry.insert(0, values[1])
        em_entry.insert(0, values[2])
        us_entry.insert(0, values[3])
        return True
    else:
        tk.messagebox.showinfo("ALERTA", "Selecione um REGISTRO na tabela de dados.")
        return False


def clearEntries():
    id_entry.config(state='normal')
    id_entry.delete(0, 'end')
    id_entry.config(state='readonly')

    nm_entry.delete(0, 'end')
    em_entry.delete(0, 'end')
    us_entry.delete(0, 'end')
    pw_entry.delete(0, 'end')

    for i in tree.get_children():
        tree.delete(i)


def insert_cliente():
    nome = nm_entry.get()
    email = em_entry.get()
    usuario = us_entry.get()
    pwd = pw_entry.get()

    if (nome == "" or email == "" or usuario == "" or pwd == ""):
        tk.messagebox.showinfo("ALERTA", "Preencha [nome], [email], [usuario] e [senha].")
        return

    conexao = get_db_connection()
    if not conexao: return

    try:
        cursor = conexao.cursor()
        hashed_pwd = hash_password(pwd)

        comandoC = f"INSERT INTO {TABLE_CLIENTE} (nome, email, usuario, senha) VALUES (%s, %s, %s, %s)"
        dados = (nome, email, usuario, hashed_pwd)
        cursor.execute(comandoC, dados)

        conexao.commit()
        tk.messagebox.showinfo("Status", "Cadastro de Cliente realizado com sucesso!")
        clearEntries()
        cursor.close()
        conexao.close()
        selectAllRows()
    except mysql.connector.Error as err:
        msg = f"Erro ao inserir cliente: {err}"
        tk.messagebox.showerror("ERRO SQL", msg)


def delete_cliente():
    ident = id_entry.get()
    if ident == "":
        tk.messagebox.showinfo("ALERTA", "Selecione um registro válido na tabela.")
        return

    response = tk.messagebox.askyesno("Confirmar", f"Tem certeza que deseja deletar o Cliente ID {ident}?")
    if response:
        conexao = get_db_connection()
        if not conexao: return

        try:
            cursor = conexao.cursor()
            comandoD = f"DELETE FROM {TABLE_CLIENTE} WHERE idCliente = %s"
            cursor.execute(comandoD, (ident,))

            conexao.commit()
            tk.messagebox.showinfo("Status", "Exclusão bem-sucedida!")
            cursor.close()
            conexao.close()
            clearEntries()
            selectAllRows()
        except mysql.connector.Error as err:
            msg = f"Erro ao deletar cliente: {err}"
            tk.messagebox.showerror("ERRO SQL", msg)


def update_cliente():
    ident = id_entry.get()
    pwd = pw_entry.get()
    nome = nm_entry.get()
    email = em_entry.get()
    usuario = us_entry.get()

    if ident == "":
        tk.messagebox.showinfo("ALERTA", "Selecione um registro para atualizar.")
        return

    conexao = get_db_connection()
    if not conexao: return

    try:
        cursor = conexao.cursor()

        comandoU_base = f"UPDATE {TABLE_CLIENTE} SET nome = %s, email = %s, usuario = %s"
        dados = [nome, email, usuario]

        if pwd != "":
            hashed_pwd = hash_password(pwd)
            comandoU_base += ", senha = %s"
            dados.append(hashed_pwd)

        comandoU_final = comandoU_base + f" WHERE idCliente = %s"
        dados.append(ident)

        cursor.execute(comandoU_final, tuple(dados))

        conexao.commit()
        tk.messagebox.showinfo("Status", "Atualização bem-sucedida!")
        cursor.close()
        conexao.close()
    except mysql.connector.Error as err:
        msg = f"Erro ao atualizar cliente: {err}"
        tk.messagebox.showerror("ERRO SQL", msg)

    clearEntries()
    selectAllRows()


def insert_carro(nome, descricao, valor, id_modelo):
    if not id_modelo:
        tk.messagebox.showerror("ALERTA", "É necessário informar o ID do Modelo.")
        return

    conexao = get_db_connection()
    if not conexao: return

    try:
        cursor = conexao.cursor()
        comando = f"""
        INSERT INTO {TABLE_CARRO} (nome, descricao, valor, fkIdModelo) 
        VALUES (%s, %s, %s, %s)
        """
        dados = (nome, "Descrição Padrão", valor, id_modelo)
        cursor.execute(comando, dados)
        conexao.commit()
        tk.messagebox.showinfo("Status", f"Carro '{nome}' cadastrado com sucesso no Modelo {id_modelo}!")

        cursor.close()
        conexao.close()

    except mysql.connector.Error as err:
        if err.errno == 1452:
            tk.messagebox.showerror("ERRO DE INTEGRIDADE (FK)",
                                    "O ID do Modelo fornecido não existe na tabela 'modelo'.")
        else:
            msg = f"Erro ao inserir carro: {err}"
            tk.messagebox.showerror("ERRO SQL", msg)


def open_carro_window():
    carro_win = tk.Toplevel(root)
    carro_win.title("Teste de Integridade Referencial: Carro/Modelo (FK)")
    carro_win.geometry("400x350")
    carro_win.style = ttk.Style()
    carro_win.style.theme_use("alt")

    # Campos de Entrada
    tk.Label(carro_win, text="Nome Carro:").pack(pady=5)
    carro_nm_entry = tk.Entry(carro_win)
    carro_nm_entry.pack()

    tk.Label(carro_win, text="Valor:").pack(pady=5)
    carro_val_entry = tk.Entry(carro_win)
    carro_val_entry.pack()

    tk.Label(carro_win, text="ID Modelo (FK):").pack(pady=5)
    modelo_id_entry = tk.Entry(carro_win)
    modelo_id_entry.pack()
    tk.Label(carro_win, text="(Tente um ID que não existe, como '9999', para testar a FK).",
             font=("verdana", 8)).pack()

    def handle_insert():
        try:
            nome = carro_nm_entry.get()
            valor_str = carro_val_entry.get().replace(',', '.')
            if not nome or not valor_str or not modelo_id_entry.get():
                tk.messagebox.showerror("ERRO", "Preencha todos os campos.")
                return

            valor = float(valor_str)
            id_mod = int(modelo_id_entry.get())

            insert_carro(nome, "Descrição Padrão", valor, id_mod)

        except ValueError:
            tk.messagebox.showerror("ERRO", "Valor ou ID de Modelo inválido. Use números.")

    tk.Button(carro_win, text="Cadastrar Carro (Testar FK)", command=handle_insert,
              font=("verdana", 12, "bold")).pack(pady=15)

    tk.Button(carro_win, text="Fechar", command=carro_win.destroy, font=("verdana", 10)).pack()


root = tk.Tk()
root.title("TDE - Implementação CRUD (Tabela Cliente - Projeto Carros)")
root.geometry("700x670+400+50")
root.style = ttk.Style()
root.style.theme_use("alt")

id = tk.Label(root, text="ID Cliente:", font=("verdana 15"))
id.place(x=50, y=250)
id_entry = tk.Entry(root, font=("verdana 15"), state='readonly')
id_entry.place(x=150, y=250)

nm = tk.Label(root, text="Nome:", font=("verdana 15"))
nm.place(x=50, y=300)
nm_entry = tk.Entry(root, font=("verdana 15"))
nm_entry.place(x=150, y=300)

em = tk.Label(root, text="Email:", font=("verdana 15"))
em.place(x=50, y=350)
em_entry = tk.Entry(root, font=("verdana 15"))
em_entry.place(x=150, y=350)

us = tk.Label(root, text="Usuario:", font=("verdana 15"))
us.place(x=50, y=400)
us_entry = tk.Entry(root, font=("verdana 15"))
us_entry.place(x=150, y=400)

pw = tk.Label(root, text="Senha:", font=("verdana 15"))
pw.place(x=50, y=450)
pw_entry = tk.Entry(root, font=("verdana 15"), show="*")
pw_entry.place(x=150, y=450)

tree = ttk.Treeview(root, column=("ID", "Nome", "Email", "Usuario"), show='headings')
tree.column("#1", anchor=tk.CENTER, minwidth=50, width=60, stretch=False)
tree.heading("#1", text="ID")
tree.column("#2", anchor=tk.W, minwidth=150, width=150, stretch=False)
tree.heading("#2", text="Nome")
tree.column("#3", anchor=tk.W, minwidth=180, width=180, stretch=False)
tree.heading("#3", text="Email")
tree.column("#4", anchor=tk.CENTER, minwidth=150, width=150, stretch=False)
tree.heading("#4", text="Usuario")
tree.pack(padx=10, pady=10)

btninsert = tk.Button(root, text="INSERT", command=insert_cliente, font=("verdana", 15)).place(x=50, y=500)
btnselectALL = tk.Button(root, text="SELECT ALL", command=selectAllRows, font=("verdana", 15)).place(x=150, y=500)
btnselectOne = tk.Button(root, text="SELECT (Fill)", command=selectRow, font=("verdana", 15)).place(x=290, y=500)
btnDelete = tk.Button(root, text="DELETE", command=delete_cliente, font=("verdana", 15)).place(x=150, y=550)
btnUpdate = tk.Button(root, text="UPDATE", command=update_cliente, font=("verdana", 15)).place(x=260, y=550)

btnFKTest = tk.Button(root, text="TESTE FK: CADASTRAR CARRO", command=open_carro_window,
                      font=("verdana", 12, "bold"), bg='#000000', fg='#000000').place(x=400, y=550)

btnClearAll = tk.Button(root, text="LIMPAR TELA", command=clearEntries, font=("verdana", 15),
                        bg='#000000', fg='#000000').place(x=170, y=600)

selectAllRows()
root.mainloop()