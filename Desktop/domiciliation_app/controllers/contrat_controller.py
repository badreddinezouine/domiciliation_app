import csv
import io
from flask import Blueprint, render_template, request, redirect, url_for, flash, make_response
from flask_login import login_required
from models.contrat import Contrat
from models.societe import Societe
from models.comptable import Comptable
from models.renouvellement import Renouvellement
from models.facture import Facture
from utils.date_utils import add_months
from datetime import date

bp = Blueprint('contrats', __name__, url_prefix='/contrats')

@bp.route('/')
@login_required
def list_contrats():
    contrats = Contrat.get_all_with_details()
    today = date.today().isoformat()
    for c in contrats:
        c['date_fin'] = Contrat.get_date_fin(c)
        # Calcul des jours restants
        if c['date_fin'] >= today:
            c['jours_restants'] = (date.fromisoformat(c['date_fin']) - date.today()).days
        else:
            c['jours_restants'] = - (date.today() - date.fromisoformat(c['date_fin'])).days
        # Nombre de renouvellements
        c['nb_renouv'] = len(Renouvellement.get_by_contrat(c['reference']))

    if request.args.get('export') == 'csv':
        output = io.StringIO()
        writer = csv.writer(output)
        writer.writerow(['Référence', 'Date début', 'Durée mois', 'Date fin', 'Société', 'ICE', 'Statut', 'Observation', 'Comptable'])
        for c in contrats:
            writer.writerow([
                c['reference'],
                c['date_debut'],
                c['duree_mois'],
                c['date_fin'],
                c.get('nom_societe', ''),
                c.get('ice', ''),
                c['statut'],
                c.get('observation', ''),
                c.get('nom_comptable', '')
            ])
        response = make_response(output.getvalue())
        response.headers['Content-Disposition'] = 'attachment; filename=contrats.csv'
        response.headers['Content-Type'] = 'text/csv; charset=utf-8'
        return response

    return render_template('contrats/list.html', contrats=contrats)

@bp.route('/add', methods=['GET', 'POST'])
@login_required
def add_contrat():
    societes = Societe.get_all()
    comptables = Comptable.get_all()
    if request.method == 'POST':
        ref = request.form['reference']
        date_debut = request.form['date_debut']
        duree_mois = int(request.form['duree_mois'])
        statut = request.form['statut']
        observation = request.form.get('observation')
        ice = request.form['ice']
        id_comptable = request.form.get('id_comptable')
        id_comptable = int(id_comptable) if id_comptable and id_comptable != '' else None

        # Vérifications
        if Contrat.get_by_ref(ref):
            flash('Cette référence existe déjà', 'danger')
        elif not Societe.get_by_ice(ice):
            flash('Société introuvable', 'danger')
        else:
            Contrat.create(ref, date_debut, duree_mois, statut, observation, ice, id_comptable)
            flash('Contrat créé', 'success')
            return redirect(url_for('contrats.list_contrats'))
    return render_template('contrats/form.html', contrat=None, societes=societes, comptables=comptables)

@bp.route('/edit/<int:ref>', methods=['GET', 'POST'])
@login_required
def edit_contrat(ref):
    contrat = Contrat.get_by_ref(ref)
    if not contrat:
        flash('Contrat introuvable', 'danger')
        return redirect(url_for('contrats.list_contrats'))
    societes = Societe.get_all()
    comptables = Comptable.get_all()
    if request.method == 'POST':
        date_debut = request.form['date_debut']
        duree_mois = int(request.form['duree_mois'])
        statut = request.form['statut']
        observation = request.form.get('observation')
        ice = request.form['ice']
        id_comptable = request.form.get('id_comptable')
        id_comptable = int(id_comptable) if id_comptable and id_comptable != '' else None
        if not Societe.get_by_ice(ice):
            flash('Société introuvable', 'danger')
        else:
            Contrat.update(ref, date_debut, duree_mois, statut, observation, ice, id_comptable)
            flash('Contrat modifié', 'success')
            return redirect(url_for('contrats.list_contrats'))
    return render_template('contrats/form.html', contrat=contrat, societes=societes, comptables=comptables)

@bp.route('/delete/<int:ref>')
@login_required
def delete_contrat(ref):
    # Supprime automatiquement renouvellements + facture (CASCADE)
    Contrat.delete(ref)
    flash('Contrat supprimé', 'success')
    return redirect(url_for('contrats.list_contrats'))

@bp.route('/<int:ref>')
@login_required
def detail_contrat(ref):
    contrat = Contrat.get_by_ref(ref)
    if not contrat:
        flash('Contrat introuvable', 'danger')
        return redirect(url_for('contrats.list_contrats'))
    # Infos société et gérant
    societe = Societe.get_by_ice(contrat['ice'])
    from models.gerant import Gerant
    gerant = Gerant.get_by_cin(societe['cin_gerant']) if societe else None
    # Comptable
    comptable = Comptable.get_by_id(contrat['id_comptable']) if contrat['id_comptable'] else None
    # Renouvellements
    renouvellements = Renouvellement.get_by_contrat(ref)
    renouvellements_dates = Renouvellement.get_renouvellement_dates(contrat, renouvellements)
    # Facture
    facture = Facture.get_by_contrat(ref)
    # Dates calculees
    date_fin_initial = Contrat.get_date_fin(contrat)
    today = date.today().isoformat()
    return render_template('contrats/detail.html',
                           contrat=contrat,
                           societe=societe,
                           gerant=gerant,
                           comptable=comptable,
                           renouvellements=renouvellements_dates,
                           facture=facture,
                           date_fin_initial=date_fin_initial,
                           today=today)