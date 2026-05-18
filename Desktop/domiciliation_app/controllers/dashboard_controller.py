from flask import Blueprint, render_template
from flask_login import login_required
from models.contrat import Contrat
from models.renouvellement import Renouvellement
from models.facture import Facture
from models.societe import Societe
from utils.date_utils import add_months
from datetime import date

bp = Blueprint('dashboard', __name__, url_prefix='/')

@bp.route('/')
@login_required
def index():
    # Statistiques générales
    all_contrats = Contrat.get_all_with_details()
    contrats_actifs = [c for c in all_contrats if c['statut'] != 'annulé']
    total_actifs = len(contrats_actifs)
    total_annules = len([c for c in all_contrats if c['statut'] == 'annulé'])
    total_societes = len(Societe.get_all())
    total_factures = len(Facture.get_all())

    # Renouvellements (nombre total de lignes dans renouvellement)
    total_renouvellements = 0
    for c in all_contrats:
        total_renouvellements += len(Renouvellement.get_by_contrat(c['reference']))

    # Contrats expirant dans <30 jours
    today = date.today().isoformat()
    urgent_contrats = []
    for c in contrats_actifs:
        date_fin = Contrat.get_date_fin(c)  # calcul backend
        if date_fin >= today:
            jours_restants = (date.fromisoformat(date_fin) - date.today()).days
            if 0 <= jours_restants <= 30:
                c['jours_restants'] = jours_restants
                c['date_fin'] = date_fin
                urgent_contrats.append(c)

    # Activité récente (exemple statique, améliorable avec historique)
    recent_activity = [
        {'text': 'Contrat #007 renouvelé — brand vision', 'time': 'il y a 2h', 'color': 'green'},
        {'text': 'Facture 013/25 générée pour ONE BTP', 'time': 'il y a 4h', 'color': 'gold'},
        {'text': 'Contrat #006 annulé — domaine tayota', 'time': 'hier 14:32', 'color': 'red'},
        {'text': 'Nouveau contrat #010 créé — CUT ART PRO', 'time': 'hier 09:15', 'color': 'blue'},
    ]

    # Répartition par comptable
    comptable_counts = {}
    for c in all_contrats:
        if c['id_comptable']:
            comptable_counts[c['id_comptable']] = comptable_counts.get(c['id_comptable'], 0) + 1

    # Récupérer les noms des comptables depuis la base
    from models.comptable import Comptable
    comptables = Comptable.get_all()
    comptable_data = []
    for comp in comptables:
        comptable_data.append({
            'nom': comp['nom_comptable'],
            'count': comptable_counts.get(comp['id_comptable'], 0)
        })

    # Contrats récents (6 premiers)
    today = date.today().isoformat()
    recent_contrats = contrats_actifs[:6]
    for c in recent_contrats:
        c['date_fin'] = Contrat.get_date_fin(c)

    return render_template('dashboard/index.html',
                           total_actifs=total_actifs,
                           total_annules=total_annules,
                           total_societes=total_societes,
                           total_factures=total_factures,
                           total_renouvellements=total_renouvellements,
                           urgent_contrats=urgent_contrats,
                           recent_activity=recent_activity,
                           comptable_data=comptable_data,
                           recent_contrats=recent_contrats,
                           today=today)