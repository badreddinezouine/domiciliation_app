# utils/validators.py
import re

def validate_cin(cin):
    """
    Valide le CIN (Carte d'Identité Nationale) du gérant.
    Format : 8 à 12 caractères alphanumériques, lettres majuscules ou chiffres.
    Exemples : BE123456, AB12345678, 12345678
    """
    if not cin:
        return False
    pattern = re.compile(r'^[A-Z0-9]{8,12}$', re.IGNORECASE)
    return bool(pattern.match(cin))

def validate_ice(ice):
    """
    Valide l'ICE (Identifiant Commun de l'Entreprise).
    Format : 12 à 15 chiffres.
    """
    if not ice:
        return False
    pattern = re.compile(r'^\d{12,15}$')
    return bool(pattern.match(ice))

def validate_phone(phone):
    """
    Valide un numéro de téléphone marocain ou international simple.
    Accepte : chiffres, +, espaces, tirets. Longueur 5 à 20 caractères.
    """
    if not phone:
        return False
    # Nettoyage : on enlève les espaces et tirets pour compter les chiffres
    cleaned = re.sub(r'[\s\-]', '', phone)
    # Doit commencer par 0, +, ou chiffre, et contenir uniquement chiffres et +
    if not re.match(r'^[0-9+][0-9]+$', cleaned):
        return False
    # Entre 8 et 15 chiffres (numéro marocain classique : 10 chiffres)
    digits = re.sub(r'[^0-9]', '', cleaned)
    return 8 <= len(digits) <= 15

def validate_facture_num(num):
    """
    Valide le numéro de facture au format NNN/AA (3 chiffres, slash, 2 chiffres).
    Exemple : 013/25, 001/25, 125/26
    """
    if not num:
        return False
    pattern = re.compile(r'^\d{3}/\d{2}$')
    return bool(pattern.match(num))

def validate_reference(ref):
    """
    Valide une référence de contrat (entier positif).
    """
    try:
        return int(ref) > 0
    except (TypeError, ValueError):
        return False

def validate_duree_mois(duree):
    """
    Valide que la durée en mois fait partie des valeurs autorisées.
    """
    try:
        return int(duree) in (1, 2, 3, 6, 9, 12, 18, 24)
    except (TypeError, ValueError):
        return False