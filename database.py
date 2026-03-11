import sqlite3


# conecta ao banco
def conectar():
    return sqlite3.connect("agenda.db")


# cria a tabela se não existir
def criar_tabela():

    con = conectar()
    cur = con.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS tarefas (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        titulo TEXT,
        materia TEXT,
        prioridade TEXT,
        concluida INTEGER DEFAULT 0
    )
    """)

    con.commit()
    con.close()


# inserir tarefa
def inserir_tarefa(titulo, materia, prioridade):

    con = conectar()
    cur = con.cursor()

    cur.execute(
        "INSERT INTO tarefas (titulo, materia, prioridade) VALUES (?, ?, ?)",
        (titulo, materia, prioridade)
    )

    con.commit()
    con.close()


# listar tarefas
def listar_tarefas():

    con = conectar()
    cur = con.cursor()

    cur.execute("SELECT * FROM tarefas")

    tarefas = cur.fetchall()

    con.close()

    return tarefas


# marcar como concluída
def concluir_tarefa(id):

    con = conectar()
    cur = con.cursor()

    cur.execute(
        "UPDATE tarefas SET concluida = 1 WHERE id = ?",
        (id,)
    )

    con.commit()
    con.close()


# apagar tarefa
def apagar_tarefa(id):

    con = conectar()
    cur = con.cursor()

    cur.execute(
        "DELETE FROM tarefas WHERE id = ?",
        (id,)
    )

    con.commit()
    con.close()


def criar_tabela_usuarios():

    con = conectar()
    cur = con.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS usuarios (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT,
        email TEXT UNIQUE,
        senha TEXT
    )
    """)

    con.commit()
    con.close()


def registrar_usuario(nome, email, senha):

    con = conectar()
    cur = con.cursor()

    cur.execute(
        "INSERT INTO usuarios (nome, email, senha) VALUES (?, ?, ?)",
        (nome, email, senha)
    )

    con.commit()
    con.close()


def buscar_usuario(email):

    con = conectar()
    cur = con.cursor()

    cur.execute(
        "SELECT * FROM usuarios WHERE email = ?",
        (email,)
    )

    usuario = cur.fetchone()

    con.close()

    return usuario