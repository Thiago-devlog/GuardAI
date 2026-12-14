"""
app.py - Aplicacao de login de LABORATORIO, vulneravel de proposito.

Cenario do desafio: um login que monta o SQL juntando o que a pessoa digitou.
Use apenas no seu laboratorio, para testar a skill vulnerability-analysis do
GuardAI. NUNCA use este codigo em producao.

Falha plantada: SQL Injection (CWE-89) em verificar_login().
"""

import sqlite3

from flask import Flask, request

app = Flask(__name__)
BANCO = "usuarios.db"


def verificar_login(usuario, senha):
    conexao = sqlite3.connect(BANCO)
    cursor = conexao.cursor()
    # FALHA (plantada): a consulta junta a entrada do usuario (SQL Injection)
    consulta = (
        "SELECT id FROM usuarios "
        "WHERE nome = '" + usuario + "' AND senha = '" + senha + "'"
    )
    cursor.execute(consulta)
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
    app.run(debug=True)