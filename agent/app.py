import hashlib
import hmac
import os
import secrets
import sqlite3

CAMINHO_BANCO = os.environ.get("DB_PATH", "banco_de_dados.db")


def hashar_senha(senha, sal=None):
    if sal is None:
        sal = secrets.token_bytes(16)
    derivado = hashlib.scrypt(
        senha.encode("utf-8"), salt=sal, n=2 ** 14, r=8, p=1, dklen=32
    )
    return f"scrypt$16384$8$1${sal.hex()}${derivado.hex()}"


def _conferir_senha(senha, gravada):
    try:
        algoritmo, n, r, p, sal_hex, hash_hex = gravada.split("$")
        if algoritmo != "scrypt":
            return False
        sal = bytes.fromhex(sal_hex)
        esperado = bytes.fromhex(hash_hex)
        derivado = hashlib.scrypt(
            senha.encode("utf-8"),
            salt=sal,
            n=int(n),
            r=int(r),
            p=int(p),
            dklen=len(esperado),
        )
        return hmac.compare_digest(derivado, esperado)
    except (ValueError, AttributeError, TypeError):
        return False


_HASH_DUMMY = hashar_senha("senha-inesperada")


def fazer_login(usuario, senha):
    if not isinstance(usuario, str) or not isinstance(senha, str):
        return "Usuário ou senha inválidos"
    if len(usuario) > 150 or len(senha) > 1024:
        return "Usuário ou senha inválidos"

    conexao = sqlite3.connect(CAMINHO_BANCO)
    try:
        cursor = conexao.cursor()
        cursor.execute("SELECT senha FROM usuarios WHERE usuario = ?", (usuario,))
        linha = cursor.fetchone()
    finally:
        conexao.close()

    if linha is None:
        # Mantém o tempo de resposta parecido quando o usuário não existe,
        # para facilitar enumeração de contas.
        _conferir_senha(senha, _HASH_DUMMY)
        return "Usuário ou senha inválidos"

    if _conferir_senha(senha, linha[0]):
        return "Acesso permitido"
    return "Usuário ou senha inválidos"