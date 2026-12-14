"""
app_fixed.py - Mesma aplicacao de login, com o SQL Injection corrigido.

Correcao: consulta parametrizada (o driver trata a entrada como dado, nunca
como comando). Use para o passo "corrija e valide" do desafio: peca ao GuardAI
uma nova varredura e confirme que o SQL Injection foi mitigado.

Proximo passo (fora do escopo deste arquivo): guardar a senha com hash e salt
(ex.: Argon2id) em vez de texto puro.
"""

import sqlite3

from flask import Flask, request

app = Flask(__name__)
BANCO = "usuarios.db"


def verificar_login(usuario, senha):
    conexao = sqlite3.connect(BANCO)
    cursor = conexao.cursor()
    # CORRECAO: consulta parametrizada (os "?" viram dados, nao comando)
    cursor.execute(
        "SELECT id FROM usuarios WHERE nome = ? AND senha = ?",
        (usuario, senha),
    )
    linha = cursor.fetchone()
    conexao.close()
    return linha is not None


@app.route("/login", methods=["POST"])
def login():
    usuario = request.form.get("usuario", "")
    senha = request.form.get("senha", "")
    if verificar_login(usuario, senha):
        return "Login OK"
    return "Usuario ou senha invalidos", 401


if __name__ == "__main__":
    app.run(debug=False)