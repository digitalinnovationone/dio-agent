"""Laboratório DIO Agent: login com a falha de SQL Injection corrigida.

A consulta agora é parametrizada: o dado do usuário nunca vira comando SQL.
"""
import sqlite3


def criar_banco():
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE usuarios (id INTEGER PRIMARY KEY, nome TEXT, senha TEXT)")
    conn.execute("INSERT INTO usuarios (nome, senha) VALUES ('admin', 'senha-do-lab-123')")
    conn.commit()
    return conn


def login(conn, nome, senha):
    # CORRIGIDO: consulta parametrizada (os ? recebem os valores como dados)
    consulta = "SELECT id FROM usuarios WHERE nome = ? AND senha = ?"
    return conn.execute(consulta, (nome, senha)).fetchone() is not None


if __name__ == "__main__":
    conn = criar_banco()
    nome = input("Usuário: ")
    senha = input("Senha: ")
    print("Login OK" if login(conn, nome, senha) else "Login negado")
