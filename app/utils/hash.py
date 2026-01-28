import os
import hashlib


def generate_salt() -> bytes:
    return os.urandom(32)


def hash(password: str, salt=None) -> tuple[bytes, bytes]:
    if salt is None:
        salt = generate_salt()
    elif isinstance(salt, str):
        salt = bytes.fromhex(salt)

    hashed_password = hashlib.pbkdf2_hmac(
        "sha256", password.encode("utf-8"), salt, 100000)
    return hashed_password.hex(), salt.hex()
