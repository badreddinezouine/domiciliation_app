import sqlite3
import os
from config import Config
from utils.date_utils import add_months   # fonction utilitaire définie dans utils/date_utils.py

def get_db():
    """Retourne une connexion à la base SQLite (mode Row)."""
    conn = sqlite3.connect(Config.DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Crée les tables et insère les données initiales si la base est vide."""
    conn = get_db()
    cursor = conn.cursor()

    # --- Création des tables (aucune colonne date_fin) ---
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS gerant (
            cin_gerant VARCHAR(15) PRIMARY KEY,
            nom_dirigeant VARCHAR(100) NOT NULL,
            adresse_gerant TEXT NOT NULL,
            tel_gerant VARCHAR(20) NOT NULL
        )
    ''')
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS comptable (
            id_comptable INTEGER PRIMARY KEY AUTOINCREMENT,
            nom_comptable VARCHAR(100) NOT NULL UNIQUE
        )
    ''')
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS societe (
            ice VARCHAR(15) PRIMARY KEY,
            nom_societe VARCHAR(150) NOT NULL,
            cin_gerant VARCHAR(15) NOT NULL,
            FOREIGN KEY (cin_gerant) REFERENCES gerant(cin_gerant) ON UPDATE CASCADE
        )
    ''')
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS contrat (
            reference INTEGER PRIMARY KEY,
            date_debut DATE NOT NULL,
            duree_mois TINYINT NOT NULL,
            statut VARCHAR(80) NOT NULL,
            observation VARCHAR(50),
            ice VARCHAR(15) NOT NULL,
            id_comptable INTEGER,
            FOREIGN KEY (ice) REFERENCES societe(ice) ON UPDATE CASCADE,
            FOREIGN KEY (id_comptable) REFERENCES comptable(id_comptable) ON DELETE SET NULL,
            CHECK (duree_mois IN (1,2,3,6,9,12,18,24))
        )
    ''')
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS renouvellement (
            id_renouv INTEGER PRIMARY KEY AUTOINCREMENT,
            reference INTEGER NOT NULL,
            ordre TINYINT NOT NULL,
            duree_mois TINYINT NOT NULL,
            FOREIGN KEY (reference) REFERENCES contrat(reference) ON DELETE CASCADE,
            UNIQUE(reference, ordre),
            CHECK (ordre IN (1,2))
        )
    ''')
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS facture (
            n_facture VARCHAR(10) PRIMARY KEY,
            date_emission DATE NOT NULL,
            reference INTEGER NOT NULL,
            FOREIGN KEY (reference) REFERENCES contrat(reference) ON DELETE CASCADE,
            UNIQUE(reference),
            CHECK (n_facture GLOB '[0-9][0-9][0-9]/[0-9][0-9]')
        )
    ''')

    # --- Peuplement initial si les tables sont vides ---
    cursor.execute("SELECT COUNT(*) FROM gerant")
    if cursor.fetchone()[0] == 0:
        # Gérants
        gerants = [
            ('CIN000000001','Dirigeant Société 1','Adresse Fès - Maroc','0600000000'),
            ('CIN000000002','Dirigeant Société 2','Adresse Fès - Maroc','0600000001'),
            ('CIN000000003','Dirigeant Société 3','Adresse Fès - Maroc','0600000002'),
            ('CIN000000004','Dirigeant Société 4','Adresse Fès - Maroc','0600000003'),
            ('CIN000000005','Dirigeant Société 5','Adresse Fès - Maroc','0600000004'),
            ('CIN000000006','Dirigeant Société 6','Adresse Fès - Maroc','0600000005'),
            ('CIN000000007','Dirigeant Société 7','Adresse Fès - Maroc','0600000006'),
            ('CIN000000008','Dirigeant Société 8','Adresse Fès - Maroc','0600000007'),
            ('CIN000000009','Dirigeant Société 9','Adresse Fès - Maroc','0600000008'),
            ('CIN000000010','Dirigeant Société 10','Adresse Fès - Maroc','0600000009')
        ]
        cursor.executemany("INSERT INTO gerant VALUES (?,?,?,?)", gerants)

        # Comptables
        comptables = [('pcj + bs',),('bachir',),('morchid',),('bino',),('chakour',),('adil karama conseil',)]
        cursor.executemany("INSERT INTO comptable (nom_comptable) VALUES (?)", comptables)

        # Sociétés
        societes = [
            ('003641915000008','Overland Expeditions','CIN000000001'),
            ('003646547000074','ONE BTP IMM','CIN000000002'),
            ('003645851000048','SOFICHAD','CIN000000003'),
            ('003639820000022','H&F Hectar','CIN000000004'),
            ('003653814000096','ouled khaira import export','CIN000000005'),
            ('003653087000034','domaine tayota','CIN000000006'),
            ('003652659000047','brand vision','CIN000000007'),
            ('003652437000027','we inspire marketing','CIN000000008'),
            ('003650482000044','thuasine fes','CIN000000009'),
            ('003655326000012','CUT ART PRO','CIN000000010')
        ]
        cursor.executemany("INSERT INTO societe VALUES (?,?,?)", societes)

        # Contrats (sans date_fin)
        contrats = [
            (1,'2025-01-01',6,'OK','creation','003641915000008',1),
            (2,'2025-01-01',12,'ok',None,'003646547000074',2),
            (3,'2025-01-01',6,'TP+التزام',None,'003645851000048',3),
            (4,'2025-01-02',12,'OK','RENOUVELLEMENT','003639820000022',1),
            (5,'2025-01-06',6,'إلتزام',None,'003653814000096',4),
            (6,'2025-01-06',6,'إلتزام+STA+TP+RC','annulé','003653087000034',5),
            (7,'2025-07-06',6,'إلتزام+STA+TP+RC+DOMI','RENOUVELLEMENT','003652659000047',6),
            (8,'2025-01-06',6,'إلتزام+RC',None,'003652437000027',6),
            (9,'2025-01-06',6,'RC+STA+TP+التزام',None,'003650482000044',6),
            (10,'2025-01-08',6,'OK','creation','003655326000012',1)
        ]
        cursor.executemany("INSERT INTO contrat VALUES (?,?,?,?,?,?,?)", contrats)

        # Renouvellements (sans date_fin)
        renouv = [
            (1,1,6),(1,2,6),(2,1,12),(3,1,6),(3,2,12),
            (4,1,12),(5,1,12),(7,1,6),(8,1,6),(9,1,17),(10,1,12)
        ]
        cursor.executemany("INSERT INTO renouvellement (reference, ordre, duree_mois) VALUES (?,?,?)", renouv)

        # Factures
        factures = [
            ('013/25','2025-01-15',2),('017/25','2025-01-18',3),('007/25','2025-01-12',4),
            ('021/25','2025-01-20',5),('020/25','2025-01-20',6),('015/25','2025-01-17',7),
            ('001/25','2025-01-10',8)
        ]
        cursor.executemany("INSERT INTO facture VALUES (?,?,?)", factures)

    conn.commit()
    conn.close()