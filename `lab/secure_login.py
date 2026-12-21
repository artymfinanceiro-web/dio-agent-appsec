"""Exemplo didático de consulta parametrizada com SQLite."""


def find_user(connection, username):
    """Busca um usuário sem concatenar a entrada na consulta SQL."""
    return connection.execute(
        "SELECT id, username FROM users WHERE username = ?",
        (username,),
    ).fetchone()
