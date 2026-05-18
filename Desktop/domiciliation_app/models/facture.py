from models.database import get_db

class Facture:
    @staticmethod
    def get_all():
        conn = get_db()
        cur = conn.cursor()
        cur.execute("SELECT * FROM facture ORDER BY date_emission DESC")
        rows = cur.fetchall()
        conn.close()
        return [dict(row) for row in rows]

    @staticmethod
    def get_by_num(n_facture):
        conn = get_db()
        cur = conn.cursor()
        cur.execute("SELECT * FROM facture WHERE n_facture = ?", (n_facture,))
        row = cur.fetchone()
        conn.close()
        return dict(row) if row else None

    @staticmethod
    def get_by_contrat(ref):
        conn = get_db()
        cur = conn.cursor()
        cur.execute("SELECT * FROM facture WHERE reference = ?", (ref,))
        row = cur.fetchone()
        conn.close()
        return dict(row) if row else None

    @staticmethod
    def create(n_facture, date_emission, reference):
        conn = get_db()
        cur = conn.cursor()
        cur.execute("INSERT INTO facture VALUES (?,?,?)", (n_facture, date_emission, reference))
        conn.commit()
        conn.close()

    @staticmethod
    def update(n_facture, date_emission, reference):
        conn = get_db()
        cur = conn.cursor()
        cur.execute("UPDATE facture SET date_emission=?, reference=? WHERE n_facture=?", (date_emission, reference, n_facture))
        conn.commit()
        conn.close()

    @staticmethod
    def delete(n_facture):
        conn = get_db()
        cur = conn.cursor()
        cur.execute("DELETE FROM facture WHERE n_facture=?", (n_facture,))
        conn.commit()
        conn.close()