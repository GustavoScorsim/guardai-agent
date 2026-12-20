
import hashlib
import sqlite3

import pytest

from agent.app import fazer_login, verificar_senha


USUARIO_TESTE = "guardai"
SENHA_TESTE = "GuardAI@2026"
SALT_TESTE = "a1b2c3d4e5f60718293a4b5c6d7e8f90"


def gerar_hash(senha, salt_hex):
    return hashlib.pbkdf2_hmac(
        "sha256",
        senha.encode("utf-8"),
        bytes.fromhex(salt_hex),
        100_000,
    ).hex()


@pytest.fixture
def banco_teste(tmp_path, monkeypatch):
    """Cria um banco de dados temporário e isolado."""
    monkeypatch.chdir(tmp_path)

    conexao = sqlite3.connect("banco_de_dados.db")

    try:
        conexao.execute("""
            CREATE TABLE usuarios (
                username TEXT PRIMARY KEY,
                password_hash TEXT NOT NULL,
                salt TEXT NOT NULL
            )
        """)

        conexao.execute(
            """
            INSERT INTO usuarios (username, password_hash, salt)
            VALUES (?, ?, ?)
            """,
            (
                USUARIO_TESTE,
                gerar_hash(SENHA_TESTE, SALT_TESTE),
                SALT_TESTE,
            ),
        )

        conexao.commit()
    finally:
        conexao.close()


def test_valid_login(banco_teste):
    """Valida o login com credenciais corretas."""
    assert fazer_login(
        USUARIO_TESTE, SENHA_TESTE
    ) == "Acesso Permitido!"


def test_invalid_password(banco_teste):
    """Garante a rejeição de senhas incorretas."""
    assert fazer_login(
        USUARIO_TESTE, "senha_incorreta"
    ) == "Acesso Negado."


def test_nonexistent_user(banco_teste):
    """Garante a rejeição de usuários inexistentes."""
    assert fazer_login(
        "usuario_inexistente", SENHA_TESTE
    ) == "Acesso Negado."


def test_sql_injection(banco_teste):
    """Verifica o tratamento seguro de entradas com caracteres SQL."""
    assert fazer_login(
        "guardai'--", SENHA_TESTE
    ) == "Acesso Negado."


def test_password_hash():
    """Valida a verificação de senhas com PBKDF2 e salt."""
    hash_armazenado = gerar_hash(SENHA_TESTE, SALT_TESTE)

    assert verificar_senha(
        SENHA_TESTE, hash_armazenado, SALT_TESTE
    ) is True

    assert verificar_senha(
        "senha_incorreta", hash_armazenado, SALT_TESTE
    ) is False
