# utils/date_utils.py
from datetime import date, datetime
from dateutil.relativedelta import relativedelta

def add_months(source_date, months):
    """
    Ajoute un nombre de mois à une date.
    source_date : chaîne 'YYYY-MM-DD' ou objet date/datetime.
    Retourne une chaîne 'YYYY-MM-DD'.
    """
    if isinstance(source_date, str):
        source_date = datetime.strptime(source_date, '%Y-%m-%d').date()
    elif isinstance(source_date, datetime):
        source_date = source_date.date()
    new_date = source_date + relativedelta(months=months)
    return new_date.isoformat()

def get_date_fin(date_debut, duree_mois):
    """
    Calcule la date de fin d'un contrat à partir de sa date de début et de sa durée en mois.
    Retourne une chaîne 'YYYY-MM-DD'.
    """
    return add_months(date_debut, duree_mois)

def jours_restants(date_fin_str):
    """
    Calcule le nombre de jours entre aujourd'hui et une date de fin.
    Retourne un entier (peut être négatif si dépassée).
    """
    if not date_fin_str:
        return None
    today = date.today()
    date_fin = datetime.strptime(date_fin_str, '%Y-%m-%d').date()
    return (date_fin - today).days

def est_expire(date_fin_str):
    """Retourne True si la date de fin est dans le passé."""
    return jours_restants(date_fin_str) < 0

def est_urgent(date_fin_str, seuil=30):
    """Retourne True si la date de fin est dans les `seuil` prochains jours (et non expirée)."""
    jours = jours_restants(date_fin_str)
    return jours is not None and 0 <= jours <= seuil