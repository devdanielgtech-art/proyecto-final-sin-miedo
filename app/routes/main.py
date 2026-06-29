from flask import render_template, session, request, redirect, url_for
from flask_login import login_required, current_user
from app.routes import main_bp
from app.models import Denuncia, Circulo, Noticia, Recurso, User, MiembroCirculo

@main_bp.route('/')
def index():
    total_denuncias = Denuncia.query.count()
    total_circulos = Circulo.query.count()
    total_recursos = Recurso.query.count()
    total_voluntarios = User.query.filter_by(is_volunteer=True).count()
    
    ultimas = Denuncia.query.order_by(Denuncia.fecha_denuncia.desc()).limit(5).all()
    noticias = Noticia.query.filter_by(activo=True).order_by(Noticia.fecha.desc()).limit(3).all()
    
    # Estadísticas por tipo
    tipos = {}
    for d in Denuncia.query.all():
        tipos[d.tipo_incidente] = tipos.get(d.tipo_incidente, 0) + 1
    
    # Modo oscuro desde sesión
    dark_mode = session.get('dark_mode', False)
    
    return render_template('main/index.html',
                         total_denuncias=total_denuncias,
                         total_circulos=total_circulos,
                         total_recursos=total_recursos,
                         total_voluntarios=total_voluntarios,
                         ultimas=ultimas,
                         noticias=noticias,
                         tipos=tipos,
                         dark_mode=dark_mode)

@main_bp.route('/dashboard')
@login_required
def dashboard():
    mis_denuncias = Denuncia.query.filter_by(user_id=current_user.id).all()
    
    # CORREGIDO: Usar MiembroCirculo en lugar de join directo
    mis_circulos = MiembroCirculo.query.filter_by(user_id=current_user.id, activo=True).all()
    es_voluntario = current_user.is_volunteer
    
    return render_template('main/dashboard.html',
                         mis_denuncias=mis_denuncias,
                         mis_circulos=mis_circulos,
                         es_voluntario=es_voluntario)

@main_bp.route('/toggle-dark-mode')
def toggle_dark_mode():
    session['dark_mode'] = not session.get('dark_mode', False)
    return redirect(request.referrer or url_for('main.index'))