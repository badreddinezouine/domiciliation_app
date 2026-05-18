from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required
from models.gerant import Gerant
from utils.validators import validate_cin, validate_phone

bp = Blueprint('gerants', __name__, url_prefix='/gerants')

@bp.route('/')
@login_required
def list_gerants():
    gerants = Gerant.get_all()
    return render_template('gerants/list.html', gerants=gerants)

@bp.route('/add', methods=['GET', 'POST'])
@login_required
def add_gerant():
    if request.method == 'POST':
        cin = request.form['cin']
        nom = request.form['nom']
        adresse = request.form['adresse']
        tel = request.form['tel']

        if not validate_cin(cin):
            flash('CIN invalide (8-12 caractères alphanumériques)', 'danger')
        elif not validate_phone(tel):
            flash('Numéro de téléphone invalide', 'danger')
        else:
            if Gerant.get_by_cin(cin):
                flash('Un gérant avec ce CIN existe déjà', 'danger')
            else:
                Gerant.create(cin, nom, adresse, tel)
                flash('Gérant ajouté avec succès', 'success')
                return redirect(url_for('gerants.list_gerants'))
    return render_template('gerants/form.html', gerant=None)

@bp.route('/edit/<cin>', methods=['GET', 'POST'])
@login_required
def edit_gerant(cin):
    gerant = Gerant.get_by_cin(cin)
    if not gerant:
        flash('Gérant introuvable', 'danger')
        return redirect(url_for('gerants.list_gerants'))

    if request.method == 'POST':
        nom = request.form['nom']
        adresse = request.form['adresse']
        tel = request.form['tel']
        if not validate_phone(tel):
            flash('Numéro de téléphone invalide', 'danger')
        else:
            Gerant.update(cin, nom, adresse, tel)
            flash('Gérant modifié avec succès', 'success')
            return redirect(url_for('gerants.list_gerants'))
    return render_template('gerants/form.html', gerant=gerant)

@bp.route('/delete/<cin>')
@login_required
def delete_gerant(cin):
    # Vérifier si le gérant n'est pas référencé dans une société
    from models.societe import Societe
    societes = Societe.get_all()
    if any(s['cin_gerant'] == cin for s in societes):
        flash('Impossible de supprimer : ce gérant est lié à une ou plusieurs sociétés', 'danger')
    else:
        Gerant.delete(cin)
        flash('Gérant supprimé', 'success')
    return redirect(url_for('gerants.list_gerants'))

@bp.route('/<cin>')
@login_required
def detail_gerant(cin):
    gerant = Gerant.get_by_cin(cin)
    if not gerant:
        flash('Gérant introuvable', 'danger')
        return redirect(url_for('gerants.list_gerants'))
    from models.societe import Societe
    societes = Societe.get_all()
    societes_gerant = [s for s in societes if s['cin_gerant'] == cin]
    return render_template('gerants/detail.html', gerant=gerant, societes=societes_gerant)