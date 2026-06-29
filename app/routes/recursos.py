from flask import render_template, Blueprint
from app.routes import recursos_bp
from app.models import Recurso

@recursos_bp.route('/')
def index():
    recursos = Recurso.query.all()
    return render_template('recursos/index.html', recursos=recursos)