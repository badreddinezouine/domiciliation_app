from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required
from models.contrat import Contrat
from models.renouvellement import Renouvellement
from models.societe import Societe
from utils.date_utils import add_months

bp = Blueprint('renouvellements', __name__, url_prefix='/renouvellements')

@bp.route('/add/<int:ref>', methods=['GET', 'POST'])
@login_required
def add_renouvellement(ref):
    contrat = Contrat.get_by_ref(ref)
    if not contrat:
        flash('Contrat introuvable', 'danger')
        return redirect(url_for('contrats.list_contrats'))

    societe = Societe.get_by_ice(contrat['ice'])
    contrat['nom_societe'] = societe['nom_societe'] if societe else ''

    if not Renouvellement.can_add_renouvellement(ref):
        flash('Ce contrat a déjà atteint le maximum de 2 renouvellements', 'danger')
        return redirect(url_for('contrats.detail_contrat', ref=ref))

    if request.method == 'POST':
        duree_mois = int(request.form['duree_mois'])
        try:
            Renouvellement.add_renouvellement(ref, duree_mois)
            flash('Renouvellement ajouté avec succès', 'success')
        except ValueError as e:
            flash(str(e), 'danger')
        return redirect(url_for('contrats.detail_contrat', ref=ref))

    return render_template('renouvellements/form.html', contrat=contrat)

@bp.route('/delete/<int:id_renouv>')
@login_required
def delete_renouvellement(id_renouv):
    # On a besoin de récupérer la référence du contrat avant suppression
    from models.database import get_db
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT reference FROM renouvellement WHERE id_renouv = ?", (id_renouv,))
    row = cur.fetchone()
    conn.close()
    if row:
        ref = row['reference']
        Renouvellement.delete_renouvellement(id_renouv)
        flash('Renouvellement supprimé', 'success')
        return redirect(url_for('contrats.detail_contrat', ref=ref))
    else:
        flash('Renouvellement introuvable', 'danger')
        return redirect(url_for('contrats.list_contrats'))