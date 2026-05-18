from models.database import get_db
from utils.date_utils import add_months

class Renouvellement:
    @staticmethod
    def get_by_contrat(ref):
        conn = get_db()
        cur = conn.cursor()
        cur.execute("SELECT * FROM renouvellement WHERE reference = ? ORDER BY ordre", (ref,))
        rows = cur.fetchall()
        conn.close()
        return [dict(row) for row in rows]

    @staticmethod
    def get_last_ordre(ref):
        """Retourne le numéro d'ordre maximum pour un contrat (0 si aucun)."""
        conn = get_db()
        cur = conn.cursor()
        cur.execute("SELECT MAX(ordre) FROM renouvellement WHERE reference = ?", (ref,))
        max_ordre = cur.fetchone()[0]
        conn.close()
        return max_ordre if max_ordre else 0

    @staticmethod
    def can_add_renouvellement(ref):
        """Vérifie si on peut ajouter un renouvellement (max 2)."""
        return Renouvellement.get_last_ordre(ref) < 2

    @staticmethod
    def add_renouvellement(ref, duree_mois):
        """Ajoute un renouvellement (ordre automatique = dernier_ordre+1). Vérifie max 2."""
        if not Renouvellement.can_add_renouvellement(ref):
            raise ValueError("Impossible d'ajouter plus de 2 renouvellements pour ce contrat.")
        ordre = Renouvellement.get_last_ordre(ref) + 1
        conn = get_db()
        cur = conn.cursor()
        cur.execute("INSERT INTO renouvellement (reference, ordre, duree_mois) VALUES (?,?,?)",
                    (ref, ordre, duree_mois))
        conn.commit()
        conn.close()

    @staticmethod
    def delete_renouvellement(id_renouv):
        conn = get_db()
        cur = conn.cursor()
        cur.execute("DELETE FROM renouvellement WHERE id_renouv = ?", (id_renouv,))
        conn.commit()
        conn.close()

    @staticmethod
    def get_renouvellement_dates(contrat_dict, renouvellements_list):
        """
        Calcule les dates de début et de fin pour chaque renouvellement,
        en fonction du contrat et des renouvellements existants (dans l'ordre).
        Retourne une liste de dict avec : ordre, duree_mois, date_debut, date_fin.
        """
        if not renouvellements_list:
            return []
        # La date de début du premier renouvellement = date_fin du contrat
        current_start = add_months(contrat_dict['date_debut'], contrat_dict['duree_mois'])
        results = []
        for r in renouvellements_list:
            end = add_months(current_start, r['duree_mois'])
            results.append({
                'ordre': r['ordre'],
                'duree_mois': r['duree_mois'],
                'date_debut': current_start,
                'date_fin': end
            })
            current_start = end
        return results