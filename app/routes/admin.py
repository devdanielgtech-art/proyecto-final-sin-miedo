from flask import render_template, Blueprint, redirect, url_for, flash, request, jsonify
from flask_login import login_required, current_user
from app.extensions import db
from app.models import Denuncia, User, Circulo, Noticia, Recurso, ForoPost

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')

@admin_bp.route('/')
@login_required
def dashboard():
    if current_user.role != 'admin':
        flash('No tienes permisos', 'danger')
        return redirect(url_for('main.index'))
    
    total_denuncias = Denuncia.query.count()
    total_usuarios = User.query.count()
    total_circulos = Circulo.query.count()
    total_foros = ForoPost.query.count()
    pendientes = Denuncia.query.filter_by(estado='pendiente').count()
    
    zonas = {}
    for d in Denuncia.query.all():
        if d.ubicacion:
            zona = d.ubicacion.split(',')[0].strip() if ',' in d.ubicacion else d.ubicacion
            zonas[zona] = zonas.get(zona, 0) + 1
    
    tipos = {}
    for d in Denuncia.query.all():
        tipos[d.tipo_incidente] = tipos.get(d.tipo_incidente, 0) + 1
    
    denuncias = Denuncia.query.order_by(Denuncia.fecha_denuncia.desc()).limit(20).all()
    usuarios = User.query.all()
    
    return render_template('admin/dashboard.html',
                         total_denuncias=total_denuncias,
                         total_usuarios=total_usuarios,
                         total_circulos=total_circulos,
                         total_foros=total_foros,
                         pendientes=pendientes,
                         zonas=zonas,
                         tipos=tipos,
                         denuncias=denuncias,
                         usuarios=usuarios)

@admin_bp.route('/denuncias')
@login_required
def denuncias():
    if current_user.role != 'admin':
        flash('No tienes permisos', 'danger')
        return redirect(url_for('main.index'))
    
    todas = Denuncia.query.order_by(Denuncia.fecha_denuncia.desc()).all()
    return render_template('admin/denuncias.html', denuncias=todas)

@admin_bp.route('/denuncia/<int:id>/estado', methods=['POST'])
@login_required
def cambiar_estado(id):
    if current_user.role != 'admin':
        flash('No tienes permisos', 'danger')
        return redirect(url_for('main.index'))
    
    denuncia = Denuncia.query.get_or_404(id)
    estado = request.form.get('estado')
    
    if estado in ['pendiente', 'en_revision', 'en_proceso', 'derivada', 'cerrada']:
        denuncia.estado = estado
        db.session.commit()
        flash('Estado actualizado', 'success')
    
    return redirect(url_for('admin.denuncias'))

@admin_bp.route('/usuarios')
@login_required
def usuarios():
    if current_user.role != 'admin':
        flash('No tienes permisos', 'danger')
        return redirect(url_for('main.index'))
    
    usuarios = User.query.all()
    return render_template('admin/usuarios.html', usuarios=usuarios)

@admin_bp.route('/api/estadisticas')
@login_required
def api_estadisticas():
    if current_user.role != 'admin':
        return jsonify({'error': 'No autorizado'}), 403
    
    tipos = {}
    for d in Denuncia.query.all():
        tipos[d.tipo_incidente] = tipos.get(d.tipo_incidente, 0) + 1
    
    meses = {}
    for d in Denuncia.query.all():
        mes = d.fecha_denuncia.strftime('%Y-%m')
        meses[mes] = meses.get(mes, 0) + 1
    
    return jsonify({
        'tipos': tipos,
        'meses': meses,
        'total': Denuncia.query.count(),
        'pendientes': Denuncia.query.filter_by(estado='pendiente').count()
    })