from flask import render_template, Blueprint
from flask_login import login_required
from app.routes import mapa_bp
from app.models import Recurso, Denuncia

mapa_bp = Blueprint('mapa', __name__, url_prefix='/mapa')

@mapa_bp.route('/')
@login_required
def index():
    # Recursos con coordenadas
    recursos = Recurso.query.filter(Recurso.latitud.isnot(None)).all()
    
    # Denuncias con ubicación (anónimas, sin datos personales)
    denuncias = Denuncia.query.filter(Denuncia.latitud.isnot(None)).all()
    
    return render_template('mapa/index.html', recursos=recursos, denuncias=denuncias)