from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required
from models.facture import Facture
from models.contrat import Contrat
import re

bp = Blueprint('factures', __name__, url_prefix='/factures')

def validate_facture_num(num):
    return bool(re.match(r'^\d{3}/\d{2}$', num))

@bp.route('/')
@login_required
def list_factures():
    factures = Facture.get_all()
    contrats = {c['reference']: c for c in Contrat.get_all_with_details()}
    for f in factures:
        contrat = contrats.get(f['reference'])
        f['nom_societe'] = contrat['nom_societe'] if contrat else '?'
    return render_template('factures/list.html', factures=factures)

@bp.route('/add', methods=['GET', 'POST'])
@login_required
def add_facture():
    contrats = Contrat.get_all_with_details()
    if request.method == 'POST':
        n_facture = request.form['n_facture']
        date_emission = request.form['date_emission']
        reference = int(request.form['reference'])

        if not validate_facture_num(n_facture):
            flash('Format de facture invalide (ex: 001/25)', 'danger')
        elif Facture.get_by_num(n_facture):
            flash('Cette facture existe déjà', 'danger')
        elif not Contrat.get_by_ref(reference):
            flash('Contrat inexistant', 'danger')
        elif Facture.get_by_contrat(reference):
            flash('Ce contrat a déjà une facture', 'danger')
        else:
            Facture.create(n_facture, date_emission, reference)
            flash('Facture ajoutée', 'success')
            return redirect(url_for('factures.list_factures'))
    return render_template('factures/form.html', facture=None, contrats=contrats)

@bp.route('/edit/<n_facture>', methods=['GET', 'POST'])
@login_required
def edit_facture(n_facture):
    facture = Facture.get_by_num(n_facture)
    if not facture:
        flash('Facture introuvable', 'danger')
        return redirect(url_for('factures.list_factures'))
    contrats = Contrat.get_all_with_details()
    if request.method == 'POST':
        date_emission = request.form['date_emission']
        reference = int(request.form['reference'])
        if not Contrat.get_by_ref(reference):
            flash('Contrat inexistant', 'danger')
        else:
            # Changement possible de référence, mais attention à l'unicité
            if reference != facture['reference'] and Facture.get_by_contrat(reference):
                flash('Le nouveau contrat a déjà une facture', 'danger')
            else:
                Facture.update(n_facture, date_emission, reference)
                flash('Facture modifiée', 'success')
                return redirect(url_for('factures.list_factures'))
    return render_template('factures/form.html', facture=facture, contrats=contrats)

@bp.route('/delete/<n_facture>')
@login_required
def delete_facture(n_facture):
    Facture.delete(n_facture)
    flash('Facture supprimée', 'success')
    return redirect(url_for('factures.list_factures'))