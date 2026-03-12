from flask import Flask, render_template, request, redirect,session

from database import *

app = Flask(__name__)
app.secret_key = "segredo123"

# cria tabela ao iniciar
criar_tabela()
criar_tabela_usuarios()


# página principal
@app.route("/")
def home():

    if "usuario" not in session:
        return redirect("/login")

    tarefas = listar_tarefas()

    return render_template(
        "index.html",
        tarefas=tarefas,
        usuario=session["usuario"]
    )


# criar tarefa
@app.route("/criar", methods=["POST"])
def criar():

    titulo = request.form["titulo"]
    materia = request.form["materia"]
    prioridade = request.form["prioridade"]

    inserir_tarefa(titulo, materia, prioridade)

    return redirect("/")


# concluir tarefa
@app.route("/concluir/<int:id>")
def concluir(id):

    concluir_tarefa(id)

    return redirect("/")


# apagar tarefa
@app.route("/apagar/<int:id>")
def apagar(id):

    apagar_tarefa(id)

    return redirect("/")


@app.route("/register", methods=["GET","POST"])
def register():

    if request.method == "POST":

        nome = request.form["nome"]
        email = request.form["email"]
        senha = request.form["senha"]

        usuario = buscar_usuario(email)

        if usuario:
            return "Email já cadastrado!"

        registrar_usuario(nome,email,senha)

        return redirect("/login")

    return render_template("register.html")


@app.route("/login", methods=["GET","POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]
        senha = request.form["senha"]

        usuario = buscar_usuario(email)

        if usuario and usuario[3] == senha:

            session["usuario"] = usuario[1]

            return redirect("/")

    return render_template("login.html")


@app.route("/logout")
def logout():

    session.clear()

    return redirect("/login")


app.run(debug=True)