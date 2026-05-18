from models.database import get_db

class Gerant:
    @staticmethod
    def get_all():
        conn = get_db()
        cur = conn.cursor()
        cur.execute("SELECT * FROM gerant ORDER BY nom_dirigeant")
        rows = cur.fetchall()
        conn.close()
        return [dict(row) for row in rows]

    @staticmethod
    def get_by_cin(cin):
        conn = get_db()
        cur = conn.cursor()
        cur.execute("SELECT * FROM gerant WHERE cin_gerant = ?", (cin,))
        row = cur.fetchone()
        conn.close()
        return dict(row) if row else None

    @staticmethod
    def create(cin, nom, adresse, tel):
        conn = get_db()
        cur = conn.cursor()
        cur.execute("INSERT INTO gerant VALUES (?,?,?,?)", (cin, nom, adresse, tel))
        conn.commit()
        conn.close()

    @staticmethod
    def update(cin, nom, adresse, tel):
        conn = get_db()
        cur = conn.cursor()
        cur.execute("UPDATE gerant SET nom_dirigeant=?, adresse_gerant=?, tel_gerant=? WHERE cin_gerant=?",
                    (nom, adresse, tel, cin))
        conn.commit()
        conn.close()

    @staticmethod
    def delete(cin):
        conn = get_db()
        cur = conn.cursor()
        cur.execute("DELETE FROM gerant WHERE cin_gerant=?", (cin,))
        conn.commit()
        conn.close()