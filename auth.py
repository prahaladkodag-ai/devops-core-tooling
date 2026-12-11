def authenticate(user, password):
    """Mock authentication."""
    return user == "admin" and password == "secret"
