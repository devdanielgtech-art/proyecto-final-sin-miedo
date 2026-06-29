from flask import jsonify, request, Blueprint
from flask_login import login_required, current_user
from app.routes import api_bp
from app.models import Denuncia, User, Estadistica
from app.services.ia_service import IAService

api_bp = Blueprint('api', __name__, url_prefix='/api')

@api_bp.route('/estadisticas')
@login_required
def estadisticas():
    total = Denuncia.query.count()
    pendientes = Denuncia.query.filter_by(estado='pendiente').count()
    resueltas = Denuncia.query.filter_by(estado='cerrada').count()
    
    return jsonify({
        'total': total,
        'pendientes': pendientes,
        'resueltas': resueltas,
        'usuarios': User.query.count()
    })

@api_bp.route('/consejos', methods=['POST'])
def consejos():
    data = request.get_json()
    tipo = data.get('tipo', 'violencia_fisica')
    descripcion = data.get('descripcion', '')
    
    urgencia = IAService.analizar_urgencia(descripcion)
    consejos = IAService.obtener_consejos(tipo, urgencia)
    
    return jsonify({
        'urgencia': urgencia,
        'consejos': consejos
    })

@api_bp.route('/evaluar-riesgo', methods=['POST'])
def evaluar_riesgo():
    data = request.get_json()
    resultado = IAService.evaluar_riesgo(data)
    return jsonify({'riesgo': resultado})