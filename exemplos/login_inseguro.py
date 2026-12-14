"""
ARQUIVO DE TESTE - INSEGURO DE PROPOSITO.

Use este arquivo para testar a skill de revisao de seguranca do GuardAI.
Ele tem falhas plantadas de proposito. NUNCA use este codigo de verdade.

Peca ao agente algo como:
    "Revisa a seguranca do arquivo exemplos/login_inseguro.py
     e liste os achados por gravidade."
"""

import hashlib
import os
import sqlite3

BANCO = "usuarios.db"
SEGREDO_API = "sk-teste-1234567890"  # falha: segredo escrito no codigo


def login(usuario, senha):
    conexao = sqlite3.connect(BANCO)
    cursor = conexao.cursor()
    # falha: SQL injection (query montada com f-string e entrada do usuario)
    consulta = f"SELECT id FROM usuarios WHERE nome = '{usuario}' AND senha = '{senha}'"
    cursor.execute(consulta)
    linha = cursor.fetchone()
    conexao.close()
    return linha is not None


def cadastrar(usuario, senha):
    conexao = sqlite3.connect(BANCO)
    cursor = conexao.cursor()
    # falha: hash fraco (MD5 sem salt)
    senha_hash = hashlib.md5(senha.encode()).hexdigest()
    cursor.execute(
        f"INSERT INTO usuarios (nome, senha) VALUES ('{usuario}', '{senha_hash}')"
    )
    conexao.commit()
    conexao.close()


def ler_relatorio(nome_arquivo):
    # falha: path traversal (le qualquer caminho sem validar)
    with open(nome_arquivo, "r", encoding="utf-8") as arquivo:
        return arquivo.read()


def ping(host):
    # falha: command injection (entrada do usuario concatenada no comando)
    return os.system("ping -n 1 " + host)
