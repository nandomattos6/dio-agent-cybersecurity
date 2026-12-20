import sqlite3


def criar_banco(conn: sqlite3.Connection) -> None:
    cursor = conn.cursor()
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            usuario TEXT NOT NULL UNIQUE,
            senha TEXT NOT NULL
        )
        """
    )
    cursor.execute(
        "INSERT OR IGNORE INTO usuarios (usuario, senha) VALUES ('admin', 'segredo123')"
    )
    conn.commit()


def login(conn: sqlite3.Connection, usuario: str, senha: str) -> bool:
    cursor = conn.cursor()
    # Seguro: consulta parametrizada separa o comando SQL dos dados do usuário
    query = "SELECT id, usuario FROM usuarios WHERE usuario = ? AND senha = ?"
    cursor.execute(query, (usuario, senha))
    resultado = cursor.fetchone()
    return resultado is not None


if __name__ == "__main__":
    conexao = sqlite3.connect(":memory:")
    criar_banco(conexao)

    print("Login normal (válido):", login(conexao, "admin", "segredo123"))
    print("Login normal (inválido):", login(conexao, "admin", "errada"))
    print("Exploração (SQLi):", login(conexao, "admin' -- ", "qualquer"))
    conexao.close()
