from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required
from models.societe import Societe
from models.gerant import Gerant
from utils.validators import validate_ice

bp = Blueprint('societes', __name__, url_prefix='/societes')

@bp.route('/')
@login_required
def list_societes():
    societes = Societe.get_all()
    for s in societes:
        g = Gerant.get_by_cin(s['cin_gerant'])
        s['nom_dirigeant'] = g['nom_dirigeant'] if g else ''
    return render_template('societes/list.html', societes=societes)

@bp.route('/add', methods=['GET', 'POST'])
@login_required
def add_societe():
    gerants = Gerant.get_all()
    if request.method == 'POST':
        ice = request.form['ice']
        nom = request.form['nom']
        cin_gerant = request.form['cin_gerant']

        if not validate_ice(ice):
            flash('ICE invalide (12-15 chiffres)', 'danger')
        elif not Gerant.get_by_cin(cin_gerant):
            flash('Gérant introuvable', 'danger')
        else:
            if Societe.get_by_ice(ice):
                flash('Une société avec cet ICE existe déjà', 'danger')
            else:
                Societe.create(ice, nom, cin_gerant)
                flash('Société ajoutée', 'success')
                return redirect(url_for('societes.list_societes'))
    return render_template('societes/form.html', societe=None, gerants=gerants)

@bp.route('/edit/<ice>', methods=['GET', 'POST'])
@login_required
def edit_societe(ice):
    societe = Societe.get_by_ice(ice)
    if not societe:
        flash('Société introuvable', 'danger')
        return redirect(url_for('societes.list_societes'))
    gerants = Gerant.get_all()
    if request.method == 'POST':
        nom = request.form['nom']
        cin_gerant = request.form['cin_gerant']
        if not Gerant.get_by_cin(cin_gerant):
            flash('Gérant introuvable', 'danger')
        else:
            Societe.update(ice, nom, cin_gerant)
            flash('Société modifiée', 'success')
            return redirect(url_for('societes.list_societes'))
    return render_template('societes/form.html', societe=societe, gerants=gerants)

@bp.route('/delete/<ice>')
@login_required
def delete_societe(ice):
    # Vérifier si la société a des contrats
    from models.contrat import Contrat
    contrats = Contrat.get_all()
    if any(c['ice'] == ice for c in contrats):
        flash('Impossible de supprimer : cette société a des contrats associés', 'danger')
    else:
        Societe.delete(ice)
        flash('Société supprimée', 'success')
    return redirect(url_for('societes.list_societes'))

@bp.route('/<ice>')
@login_required
def detail_societe(ice):
    societe = Societe.get_by_ice(ice)
    if not societe:
        flash('Société introuvable', 'danger')
        return redirect(url_for('societes.list_societes'))
    gerant = Gerant.get_by_cin(societe['cin_gerant'])
    from models.contrat import Contrat
    contrats = [c for c in Contrat.get_all() if c['ice'] == ice]
    for c in contrats:
        c['date_fin'] = Contrat.get_date_fin(c)
    return render_template('societes/detail.html', societe=societe, gerant=gerant, contrats=contrats)