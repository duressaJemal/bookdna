import secrets
import base64

def generate_token():
    token_bytes = secrets.token_bytes(24)
    token = base64.urlsafe_b64encode(token_bytes).decode().rstrip("=")
    return token
