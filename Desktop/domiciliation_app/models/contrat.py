from models.database import get_db
from utils.date_utils import add_months   # calcul de date_fin côté backend

class Contrat:
    @staticmethod
    def get_all():
        conn = get_db()
        cur = conn.cursor()
        cur.execute("SELECT * FROM contrat ORDER BY reference")
        rows = cur.fetchall()
        conn.close()
        return [dict(row) for row in rows]

    @staticmethod
    def get_by_ref_with_details(ref):
        conn = get_db()
        cur = conn.cursor()
        cur.execute("""
            SELECT c.*, s.nom_societe, s.ice, g.nom_dirigeant, g.tel_gerant, co.nom_comptable
            FROM contrat c
            JOIN societe s ON c.ice = s.ice
            JOIN gerant g ON s.cin_gerant = g.cin_gerant
            LEFT JOIN comptable co ON c.id_comptable = co.id_comptable
            WHERE c.reference = ?
        """, (ref,))
        row = cur.fetchone()
        conn.close()
        return dict(row) if row else None

    @staticmethod
    def get_by_ref(ref):
        conn = get_db()
        cur = conn.cursor()
        cur.execute("SELECT * FROM contrat WHERE reference = ?", (ref,))
        row = cur.fetchone()
        conn.close()
        return dict(row) if row else None

    @staticmethod
    def create(ref, date_debut, duree_mois, statut, observation, ice, id_comptable):
        conn = get_db()
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO contrat (reference, date_debut, duree_mois, statut, observation, ice, id_comptable)
            VALUES (?,?,?,?,?,?,?)
        """, (ref, date_debut, duree_mois, statut, observation, ice, id_comptable))
        conn.commit()
        conn.close()

    @staticmethod
    def update(ref, date_debut, duree_mois, statut, observation, ice, id_comptable):
        conn = get_db()
        cur = conn.cursor()
        cur.execute("""
            UPDATE contrat SET date_debut=?, duree_mois=?, statut=?, observation=?, ice=?, id_comptable=?
            WHERE reference=?
        """, (date_debut, duree_mois, statut, observation, ice, id_comptable, ref))
        conn.commit()
        conn.close()

    @staticmethod
    def delete(ref):
        conn = get_db()
        cur = conn.cursor()
        cur.execute("DELETE FROM contrat WHERE reference=?", (ref,))
        conn.commit()
        conn.close()

    @staticmethod
    def get_date_fin(contrat_dict):
        """Calcule et retourne la date de fin à partir de date_debut et duree_mois."""
        return add_months(contrat_dict['date_debut'], contrat_dict['duree_mois'])

    @staticmethod
    def get_all_with_details():
        """Retourne tous les contrats avec les noms de société, gérant, comptable."""
        conn = get_db()
        cur = conn.cursor()
        cur.execute("""
            SELECT c.*, s.nom_societe, s.ice, g.nom_dirigeant, g.tel_gerant, co.nom_comptable
            FROM contrat c
            JOIN societe s ON c.ice = s.ice
            JOIN gerant g ON s.cin_gerant = g.cin_gerant
            LEFT JOIN comptable co ON c.id_comptable = co.id_comptable
            ORDER BY c.reference
        """)
        rows = cur.fetchall()
        conn.close()
        return [dict(row) for row in rows]