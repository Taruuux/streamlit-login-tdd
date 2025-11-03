from passlib.hash import bcrypt

# Almacena contraseñas en texto plano solo
USERS = {
    "admin": "admin123",
    "carol": "1234",
}

def authenticate(username: str, password: str):
    """Valida usuario y contraseña en memoria."""
    if username not in USERS:
        return None
    expected = USERS[username][:72]  
    provided = password[:72]
    if provided == expected:
        return {"username": username}
    return None
