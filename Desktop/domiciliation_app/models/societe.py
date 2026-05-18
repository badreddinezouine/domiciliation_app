from models.database import get_db

class Societe:
    @staticmethod
    def get_all():
        conn = get_db()
        cur = conn.cursor()
        cur.execute("SELECT * FROM societe ORDER BY nom_societe")
        rows = cur.fetchall()
        conn.close()
        return [dict(row) for row in rows]

    @staticmethod
    def get_by_ice(ice):
        conn = get_db()
        cur = conn.cursor()
        cur.execute("SELECT * FROM societe WHERE ice = ?", (ice,))
        row = cur.fetchone()
        conn.close()
        return dict(row) if row else None

    @staticmethod
    def create(ice, nom, cin_gerant):
        conn = get_db()
        cur = conn.cursor()
        cur.execute("INSERT INTO societe VALUES (?,?,?)", (ice, nom, cin_gerant))
        conn.commit()
        conn.close()

    @staticmethod
    def update(ice, nom, cin_gerant):
        conn = get_db()
        cur = conn.cursor()
        cur.execute("UPDATE societe SET nom_societe=?, cin_gerant=? WHERE ice=?", (nom, cin_gerant, ice))
        conn.commit()
        conn.close()

    @staticmethod
    def delete(ice):
        conn = get_db()
        cur = conn.cursor()
        cur.execute("DELETE FROM societe WHERE ice=?", (ice,))
        conn.commit()
        conn.close()