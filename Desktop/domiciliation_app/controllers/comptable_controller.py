from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required
from models.comptable import Comptable

bp = Blueprint('comptables', __name__, url_prefix='/comptables')

@bp.route('/')
@login_required
def list_comptables():
    comptables = Comptable.get_all()
    return render_template('comptables/list.html', comptables=comptables)

@bp.route('/add', methods=['GET', 'POST'])
@login_required
def add_comptable():
    if request.method == 'POST':
        nom = request.form['nom']
        if not nom.strip():
            flash('Le nom est obligatoire', 'danger')
        else:
            Comptable.create(nom)
            flash('Comptable ajouté', 'success')
            return redirect(url_for('comptables.list_comptables'))
    return render_template('comptables/form.html', comptable=None)

@bp.route('/edit/<int:id>', methods=['GET', 'POST'])
@login_required
def edit_comptable(id):
    comptable = Comptable.get_by_id(id)
    if not comptable:
        flash('Comptable introuvable', 'danger')
        return redirect(url_for('comptables.list_comptables'))
    if request.method == 'POST':
        nom = request.form['nom']
        if nom.strip():
            Comptable.update(id, nom)
            flash('Comptable modifié', 'success')
            return redirect(url_for('comptables.list_comptables'))
        else:
            flash('Nom invalide', 'danger')
    return render_template('comptables/form.html', comptable=comptable)

@bp.route('/delete/<int:id>')
@login_required
def delete_comptable(id):
    # Vérifier si le comptable est utilisé dans des contrats
    from models.contrat import Contrat
    contrats = Contrat.get_all()
    if any(c['id_comptable'] == id for c in contrats):
        flash('Ce comptable est lié à des contrats, suppression impossible', 'danger')
    else:
        Comptable.delete(id)
        flash('Comptable supprimé', 'success')
    return redirect(url_for('comptables.list_comptables'))