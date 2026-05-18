# DomiGest – Gestion de domiciliation

Application locale (Flask) pour gérer des sociétés domiciliées, contrats, renouvellements et factures.

Principales caractéristiques
- MVC simple avec SQLite
- Gestion des sociétés, gérants, contrats, factures et renouvellements
- Validation basique des champs (ex. ICE)

Prérequis
- Python 3.8+
- Git (pour la publication sur GitHub)

Installation locale
1. Cloner ou copier le dossier `domiciliation_app` sur votre machine.
2. (Optionnel mais recommandé) créer un environnement virtuel:

```bash
python -m venv .venv
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
# ou cmd
.\.venv\Scripts\activate
```

3. Installer les dépendances :

```bash
pip install -r requirements.txt
```

Initialiser la base de données
- Le projet contient `generate_db.sql` pour créer les tables et insérer des données d'exemple.
- Pour appliquer le SQL (SQLite) :

```bash
sqlite3 app.db < generate_db.sql
# ou, si vous n'avez pas sqlite3 en CLI, lancer l'app et laisser le code créer la DB
```

Lancer l'application

```bash
# depuis le dossier du projet
python app.py
```

Puis ouvrir : `http://127.0.0.1:5000`

Accès
- Utilisateur/admin par défaut : `admin` / `admin123` (modifier en production)

Publier sur GitHub (pas encore fait)
1. Créez un repo sur GitHub nommé `domiciliation_app` (ou autre).
2. Dans le dossier local, ajoutez l'origin (remplacez YOUR_GITHUB_USER) :

```bash
git remote set-url origin https://github.com/YOUR_GITHUB_USER/domiciliation_app.git
git branch -M main
git push -u origin main
```

Remarques
- L'ICE est actuellement saisi manuellement et validé côté serveur.
- Les fichiers sensibles (base de données, instance/) sont listés dans `.gitignore`.

Contribuer
- Forkez, créez une branche, envoyez une pull request.

Licence
- (Ajouter la licence de votre choix)