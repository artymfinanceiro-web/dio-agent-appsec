import sqlite3
import unittest

from lab.secure_login import find_user


class SecureLoginTests(unittest.TestCase):
    def setUp(self):
        self.connection = sqlite3.connect(":memory:")
        self.connection.execute(
            "CREATE TABLE users (id INTEGER PRIMARY KEY, username TEXT)"
        )
        self.connection.execute(
            "INSERT INTO users (username) VALUES (?)",
            ("ana",),
        )

    def tearDown(self):
        self.connection.close()

    def test_encontra_usuario_existente(self):
        result = find_user(self.connection, "ana")

        self.assertIsNotNone(result)
        self.assertEqual(result[1], "ana")

    def test_usuario_inexistente_nao_e_encontrado(self):
        result = find_user(self.connection, "usuario-inexistente")

        self.assertIsNone(result)


if __name__ == "__main__":
    unittest.main()
