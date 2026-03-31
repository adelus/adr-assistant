"""Simple admin authentication."""
import secrets
import os
from datetime import datetime, timedelta
from typing import Optional

# Simple in-memory session store (for production, use Redis or database)
sessions = {}

# Admin password from environment variable or default
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD")
if not ADMIN_PASSWORD:
    raise ValueError("ADMIN_PASSWORD environment variable must be set")

# Session expiry time
SESSION_EXPIRY_HOURS = 24

def generate_session_token() -> str:
    """Generate a secure random session token."""
    return secrets.token_urlsafe(32)

def create_session() -> str:
    """Create a new admin session and return token."""
    token = generate_session_token()
    sessions[token] = {
        "created_at": datetime.now(),
        "expires_at": datetime.now() + timedelta(hours=SESSION_EXPIRY_HOURS)
    }
    return token

def validate_session(token: Optional[str]) -> bool:
    """Check if session token is valid and not expired."""
    if not token:
        return False
    
    session = sessions.get(token)
    if not session:
        return False
    
    # Check if expired
    if datetime.now() > session["expires_at"]:
        # Clean up expired session
        del sessions[token]
        return False
    
    return True

def delete_session(token: str):
    """Delete a session (logout)."""
    if token in sessions:
        del sessions[token]

def verify_password(password: str) -> bool:
    """Verify admin password."""
    return password == ADMIN_PASSWORD