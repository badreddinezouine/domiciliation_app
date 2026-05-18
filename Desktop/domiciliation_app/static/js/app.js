// static/js/app.js
// DomiGest - Fonctions frontend

// Calcul de date de fin à partir d'une date de début et d'un nombre de mois
function computeEndDate(startDateStr, months) {
    let date = new Date(startDateStr);
    if (isNaN(date)) return '';
    date.setMonth(date.getMonth() + parseInt(months));
    return date.toISOString().slice(0, 10);
}

// Mise à jour automatique du champ date_fin (affichage) dans les formulaires
function setupDateFinAuto() {
    const startInput = document.querySelector('#date_debut');
    const durationSelect = document.querySelector('#duree_mois');
    const endDisplay = document.querySelector('#date_fin_display');

    if (startInput && durationSelect && endDisplay) {
        function updateEndDate() {
            if (startInput.value && durationSelect.value) {
                const end = computeEndDate(startInput.value, durationSelect.value);
                endDisplay.value = end;
            }
        }
        startInput.addEventListener('change', updateEndDate);
        durationSelect.addEventListener('change', updateEndDate);
        updateEndDate();
    }
}

// Désactiver le bouton de renouvellement si max 2 atteint
function checkRenewalLimit() {
    const renewalBtn = document.querySelector('#btn-add-renewal');
    if (renewalBtn && renewalBtn.dataset.currentRenewals) {
        let current = parseInt(renewalBtn.dataset.currentRenewals);
        if (current >= 2) {
            renewalBtn.disabled = true;
            renewalBtn.title = "Maximum 2 renouvellements atteint";
        }
    }
}

// Validation basique des formulaires (côté client)
function validateContractForm() {
    const form = document.querySelector('#contrat-form');
    if (!form) return;
    form.addEventListener('submit', function(e) {
        const ref = document.querySelector('#reference');
        const dateDeb = document.querySelector('#date_debut');
        if (ref && ref.value.trim() === '') {
            e.preventDefault();
            alert('La référence est obligatoire');
            return false;
        }
        if (dateDeb && dateDeb.value === '') {
            e.preventDefault();
            alert('La date de début est obligatoire');
            return false;
        }
        return true;
    });
}

// Filtrage dynamique de la liste des contrats (filtres front simple)
function setupFilters() {
    const chips = document.querySelectorAll('.fs-chip');
    const rows = document.querySelectorAll('.bt-row:not(.header)');
    if (!chips.length || !rows.length) return;

    chips.forEach(chip => {
        chip.addEventListener('click', function() {
            const filter = this.innerText.toLowerCase();
            chips.forEach(c => c.classList.remove('on'));
            this.classList.add('on');

            rows.forEach(row => {
                let show = false;
                if (filter.includes('tous')) show = true;
                else if (filter.includes('actif')) {
                    const statutPill = row.querySelector('.pill');
                    if (statutPill && statutPill.innerText.toLowerCase().includes('actif')) show = true;
                } else if (filter.includes('urgent')) {
                    const dateCell = row.querySelector('.bt-date.hot');
                    if (dateCell) show = true;
                } else if (filter.includes('renouv')) {
                    const pill = row.querySelector('.pill.renouv');
                    if (pill) show = true;
                } else if (filter.includes('annul')) {
                    const pill = row.querySelector('.pill.annule');
                    if (pill) show = true;
                }
                row.style.display = show ? '' : 'none';
            });
        });
    });
}

// Initialisation au chargement de la page
document.addEventListener('DOMContentLoaded', function() {
    setupDateFinAuto();
    checkRenewalLimit();
    validateContractForm();
    setupFilters();
});