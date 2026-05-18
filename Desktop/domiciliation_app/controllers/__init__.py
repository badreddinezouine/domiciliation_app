# Controllers du package
from .auth_controller import bp as auth_bp
from .dashboard_controller import bp as dashboard_bp
from .gerant_controller import bp as gerant_bp
from .societe_controller import bp as societe_bp
from .comptable_controller import bp as comptable_bp
from .contrat_controller import bp as contrat_bp
from .renouvellement_controller import bp as renouvellement_bp
from .facture_controller import bp as facture_bp

__all__ = [
    'auth_bp', 'dashboard_bp', 'gerant_bp', 'societe_bp',
    'comptable_bp', 'contrat_bp', 'renouvellement_bp', 'facture_bp'
]