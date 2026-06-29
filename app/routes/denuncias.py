from flask import render_template, request, redirect, url_for, flash, jsonify, current_app
from flask_login import login_required, current_user
from datetime import datetime
import os
import secrets
from werkzeug.utils import secure_filename
from app.routes import denuncias_bp
from app.extensions import db
from app.models import Denuncia
from app.services.ia_service import IAService

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ['png', 'jpg', 'jpeg', 'gif', 'mp4', 'mp3', 'pdf', 'doc', 'docx']

@denuncias_bp.route('/nueva', methods=['GET', 'POST'])
@login_required
def nueva():
    if request.method == 'POST':
        tipo = request.form.get('tipo_incidente')
        descripcion = request.form.get('descripcion')
        ubicacion = request.form.get('ubicacion')
        es_anonima = request.form.get('es_anonima') == 'on'
        fecha_incidente = request.form.get('fecha_incidente')
        
        riesgo_preguntas = {
            'amenaza': request.form.get('amenaza') == 'on',
            'control': request.form.get('control') == 'on',
            'miedo': request.form.get('miedo') == 'on'
        }
        
        nivel_riesgo = IAService.evaluar_riesgo(riesgo_preguntas)
        urgencia = IAService.analizar_urgencia(descripcion)
        consejos = IAService.obtener_consejos(tipo, urgencia)
        guia = IAService.generar_guia_accion(tipo, urgencia)
        
        denuncia = Denuncia(
            tipo_incidente=tipo,
            descripcion=descripcion,
            ubicacion=ubicacion,
            es_anonima=es_anonima,
            nivel_urgencia=urgencia,
            riesgo_evaluado=nivel_riesgo,
            consejos_ia=IAService.formatear_consejos(consejos),  # <--- FORMATEADO
            guia_accion=guia,
            user_id=current_user.id
        )
        
        if 'evidencia' in request.files:
            file = request.files['evidencia']
            if file and allowed_file(file.filename):
                filename = secure_filename(f"{secrets.token_hex(8)}_{file.filename}")
                upload_path = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
                os.makedirs(os.path.dirname(upload_path), exist_ok=True)
                file.save(upload_path)
                denuncia.evidencia = filename
        
        db.session.add(denuncia)
        db.session.commit()
        
        flash(f'Denuncia creada. Código: {denuncia.codigo_seguimiento}', 'success')
        return redirect(url_for('denuncias.seguimiento', codigo=denuncia.codigo_seguimiento))
    
    return render_template('denuncias/nueva.html')

@denuncias_bp.route('/seguimiento/<codigo>')
def seguimiento(codigo):
    denuncia = Denuncia.query.filter_by(codigo_seguimiento=codigo).first_or_404()
    return render_template('denuncias/seguimiento.html', denuncia=denuncia)

@denuncias_bp.route('/listar')
@login_required
def listar():
    denuncias = Denuncia.query.filter_by(user_id=current_user.id).order_by(Denuncia.fecha_denuncia.desc()).all()
    return render_template('denuncias/listar.html', denuncias=denuncias)

@denuncias_bp.route('/api/consejos', methods=['POST'])
def api_consejos():
    data = request.get_json()
    tipo = data.get('tipo_incidente', 'violencia_fisica')
    descripcion = data.get('descripcion', '')
    
    urgencia = IAService.analizar_urgencia(descripcion)
    consejos = IAService.obtener_consejos(tipo, urgencia)
    
    return jsonify({
        'nivel_urgencia': urgencia,
        'consejos': consejos
    })