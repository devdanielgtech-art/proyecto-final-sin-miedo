from flask import Blueprint

main_bp = Blueprint('main', __name__)
denuncias_bp = Blueprint('denuncias', __name__, url_prefix='/denuncias')
admin_bp = Blueprint('admin', __name__, url_prefix='/admin')
recursos_bp = Blueprint('recursos', __name__, url_prefix='/recursos')
circulos_bp = Blueprint('circulos', __name__, url_prefix='/circulos')
mapa_bp = Blueprint('mapa', __name__, url_prefix='/mapa')
foro_bp = Blueprint('foro', __name__, url_prefix='/foro')
api_bp = Blueprint('api', __name__, url_prefix='/api')

from app.routes import main, denuncias, admin, recursos, circulos, mapa, foro, api