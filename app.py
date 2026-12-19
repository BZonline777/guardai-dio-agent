# app.py - versao corrigida: consulta parametrizada para evitar SQL Injection.
import sqlite3

def login(usuario, senha):
    with sqlite3.connect("usuarios.db") as conn:
        cursor = conn.cursor()
        cursor.execute(
            "SELECT * FROM usuarios WHERE usuario = ? AND senha = ?",
            (usuario, senha)
        )
        resultado = cursor.fetchone()
    return resultado is not None

if __name__ == "__main__":
    u = input("Usuario: ")
    s = input("Senha: ")
    if login(u, s):
        print("Login realizado!")
    else:
        print("Usuario ou senha invalidos.")
