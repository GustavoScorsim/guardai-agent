import hashlib
import hmac
import sqlite3


def verificar_senha(senha_fornecida: str, hash_armazenado: str, salt_hex: str) -> bool:
    """Verifica a senha usando PBKDF2-HMAC-SHA256 e comparação em tempo constante."""
    salt = bytes.fromhex(salt_hex)
    hash_calculado = hashlib.pbkdf2_hmac(
        'sha256',
        senha_fornecida.encode('utf-8'),
        salt,
        100_000,
    ).hex()
    return hmac.compare_digest(hash_calculado, hash_armazenado)


def fazer_login(usuario: str, senha: str) -> str:
    conexao = sqlite3.connect('banco_de_dados.db')
    try:
        cursor = conexao.cursor()
        query = "SELECT password_hash, salt FROM usuarios WHERE username = ?"
        cursor.execute(query, (usuario,))
        resultado = cursor.fetchone()
    finally:
        conexao.close()

    if resultado:
        password_hash, salt = resultado
        if verificar_senha(senha, password_hash, salt):
            return "Acesso Permitido!"

    return "Acesso Negado."
