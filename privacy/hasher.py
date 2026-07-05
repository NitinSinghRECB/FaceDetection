import hashlib
import os

SESSION_SALT = os.urandom(16)

def hash_identifier(identifier: str) -> str:
    h = hashlib.sha256()
    h.update(SESSION_SALT + identifier.encode())
    return h.hexdigest()
