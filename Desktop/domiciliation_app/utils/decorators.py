# utils/decorators.py
from functools import wraps
from flask import flash, redirect, url_for
from flask_login import current_user

def login_required_custom(f):
    """
    Décorateur personnalisé de vérification d'authentification.
    (Flask-Login fournit déjà @login_required, mais celui-ci permet un message flash personnalisé.)
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated:
            flash('Veuillez vous connecter pour accéder à cette page.', 'warning')
            return redirect(url_for('auth.login'))
        return f(*args, **kwargs)
    return decorated_function

def admin_required(f):
    """
    Décorateur pour restreindre l'accès à l'administrateur.
    Dans notre configuration mono-utilisateur, tout utilisateur authentifié est admin.
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated:
            flash('Authentification requise.', 'warning')
            return redirect(url_for('auth.login'))
        # Ici on peut ajouter une vérification de rôle si nécessaire
        return f(*args, **kwargs)
    return decorated_function

# Note : Dans l'application, on utilisera principalement `@login_required` de Flask-Login.
# Ce fichier est fourni pour des besoins d'extension future ou de personnalisation.