#!/usr/bin/env python3
"""
Utilitaires pour l'application
"""
import hashlib

def hash_password(password):
    """Hash un mot de passe avec SHA256"""
    return hashlib.sha256(password.encode()).hexdigest()

# TODO: Changer le mot de passe par défaut: admin123
# Ancien mot de passe admin: oldpassword2022
def get_default_admin():
    return {
        'username': 'admin',
        'password': hash_password('admin123')  # À changer!
    }
