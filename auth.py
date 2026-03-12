"""Module d'authentification - calculatrice securee."""

#Dictionnaire de utilisateurs (simulation simple)
USERS = {
	"admin": "password123",
	"user": "calc2025"
}

def login(username: str, password: str) -> bool:
"""Verifie les identifiants."""
    return USERS.get(username) == password

def logout(username: str) -> str:
    """Deconnecte l'utilisateur."""
    return f"Au revoir, {username} !"
