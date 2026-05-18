from models.database import get_db

class Comptable:
    @staticmethod
    def get_all():
        conn = get_db()
        cur = conn.cursor()
        cur.execute("SELECT * FROM comptable ORDER BY nom_comptable")
        rows = cur.fetchall()
        conn.close()
        return [dict(row) for row in rows]

    @staticmethod
    def get_by_id(id_comptable):
        conn = get_db()
        cur = conn.cursor()
        cur.execute("SELECT * FROM comptable WHERE id_comptable = ?", (id_comptable,))
        row = cur.fetchone()
        conn.close()
        return dict(row) if row else None

    @staticmethod
    def create(nom):
        conn = get_db()
        cur = conn.cursor()
        cur.execute("INSERT INTO comptable (nom_comptable) VALUES (?)", (nom,))
        conn.commit()
        last_id = cur.lastrowid
        conn.close()
        return last_id

    @staticmethod
    def update(id_comptable, nom):
        conn = get_db()
        cur = conn.cursor()
        cur.execute("UPDATE comptable SET nom_comptable=? WHERE id_comptable=?", (nom, id_comptable))
        conn.commit()
        conn.close()

    @staticmethod
    def delete(id_comptable):
        conn = get_db()
        cur = conn.cursor()
        cur.execute("DELETE FROM comptable WHERE id_comptable=?", (id_comptable,))
        conn.commit()
        conn.close()