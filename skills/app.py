"""Laboratório DIO Agent: login PROPOSITALMENTE vulnerável.

Uso educacional, apenas em ambiente local de laboratório.
Falha proposital: o SQL é montado juntando o texto digitado pela pessoa.
"""
import sqlite3


def criar_banco():
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE usuarios (id INTEGER PRIMARY KEY, nome TEXT, senha TEXT)")
    conn.execute("INSERT INTO usuarios (nome, senha) VALUES ('admin', 'senha-do-lab-123')")
    conn.commit()
    return conn


def login(conn, nome, senha):
    # VULNERÁVEL: a entrada do usuário vira parte do comando SQL
    consulta = f"SELECT id FROM usuarios WHERE nome = '{nome}' AND senha = '{senha}'"
    return conn.execute(consulta).fetchone() is not None


if __name__ == "__main__":
    conn = criar_banco()
    nome = input("Usuário: ")
    senha = input("Senha: ")
    print("Login OK" if login(conn, nome, senha) else "Login negado")
