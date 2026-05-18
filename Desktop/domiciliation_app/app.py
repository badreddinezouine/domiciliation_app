import os
from flask import Flask, redirect, url_for, jsonify
from flask_login import LoginManager
from config import Config
from models.database import init_db
from controllers import (
    auth_controller, dashboard_controller, gerant_controller,
    societe_controller, comptable_controller, contrat_controller,
    renouvellement_controller, facture_controller
)

app = Flask(__name__, static_folder='static', template_folder='templates')
app.config.from_object(Config)

# Login
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'auth.login'

from models.gerant import Gerant  # after app defined to avoid circular import

@login_manager.user_loader
def load_user(user_id):
    # Only one admin – no real user table, check config
    if user_id == Config.ADMIN_USERNAME:
        class Admin:
            is_authenticated = True
            is_active = True
            is_anonymous = False
            def get_id(self): return Config.ADMIN_USERNAME
        return Admin()
    return None

# Register blueprints
app.register_blueprint(auth_controller.bp)
app.register_blueprint(dashboard_controller.bp)
app.register_blueprint(gerant_controller.bp)
app.register_blueprint(societe_controller.bp)
app.register_blueprint(comptable_controller.bp)
app.register_blueprint(contrat_controller.bp)
app.register_blueprint(renouvellement_controller.bp)
app.register_blueprint(facture_controller.bp)

# Initialize database (create tables + populate demo data)
with app.app_context():
    init_db()

@app.route('/')
def index():
    return redirect(url_for('dashboard.index'))

@app.route('/api/stats')
def api_stats():
    from models.contrat import Contrat
    from models.societe import Societe
    from models.gerant import Gerant
    from models.facture import Facture

    contrats = Contrat.get_all()
    actifs = len([c for c in contrats if c['statut'] != 'annulé'])
    total_societes = len(Societe.get_all())
    total_gerants = len(Gerant.get_all())
    total_factures = len(Facture.get_all())

    return jsonify({
        'actifs': actifs,
        'total_contrats': len(contrats),
        'total_societes': total_societes,
        'total_gerants': total_gerants,
        'total_factures': total_factures,
    })

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=Config.DEBUG)