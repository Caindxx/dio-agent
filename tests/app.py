import sqlite3

def login(usuario, senha):
    conn = sqlite3.connect("banco.db")
    cursor = conn.cursor()
    # Consulta parametrizada para evitar SQL Injection
    query = "SELECT * FROM usuarios WHERE usuario = ? AND senha = ?"
    cursor.execute(query, (usuario, senha))
    return cursor.fetchone()
