from flask import render_template, Blueprint, request, redirect, url_for, flash
from flask_login import login_required, current_user
from app.routes import foro_bp
from app.extensions import db
from app.models import ForoPost, ForoRespuesta
from datetime import datetime
import re

foro_bp = Blueprint('foro', __name__, url_prefix='/foro')

# Palabras prohibidas para moderación
PALABRAS_PROHIBIDAS = ['insulto', 'amenaza', 'odio', 'violencia', 'muerte']

@foro_bp.route('/')
def index():
    posts = ForoPost.query.filter_by(activo=True, moderado=True).order_by(ForoPost.fecha.desc()).all()
    return render_template('foro/index.html', posts=posts)

@foro_bp.route('/nuevo', methods=['GET', 'POST'])
@login_required
def nuevo():
    if request.method == 'POST':
        titulo = request.form.get('titulo')
        contenido = request.form.get('contenido')
        es_anonimo = request.form.get('es_anonimo') == 'on'
        
        # Moderación básica
        moderado = True
        for palabra in PALABRAS_PROHIBIDAS:
            if palabra in contenido.lower() or palabra in titulo.lower():
                moderado = False
                flash('Tu publicación contiene contenido inapropiado y fue bloqueada', 'danger')
                return redirect(url_for('foro.index'))
        
        post = ForoPost(
            titulo=titulo,
            contenido=contenido,
            user_id=None if es_anonimo else current_user.id,
            es_anonimo=es_anonimo,
            moderado=moderado
        )
        
        db.session.add(post)
        db.session.commit()
        
        flash('Publicación creada exitosamente', 'success')
        return redirect(url_for('foro.index'))
    
    return render_template('foro/nuevo.html')

@foro_bp.route('/responder/<int:post_id>', methods=['POST'])
@login_required
def responder(post_id):
    contenido = request.form.get('contenido')
    es_anonimo = request.form.get('es_anonimo') == 'on'
    
    # Moderación
    for palabra in PALABRAS_PROHIBIDAS:
        if palabra in contenido.lower():
            flash('Tu respuesta contiene contenido inapropiado', 'danger')
            return redirect(url_for('foro.index'))
    
    respuesta = ForoRespuesta(
        contenido=contenido,
        post_id=post_id,
        user_id=None if es_anonimo else current_user.id,
        es_anonimo=es_anonimo
    )
    
    db.session.add(respuesta)
    db.session.commit()
    
    flash('Respuesta agregada', 'success')
    return redirect(url_for('foro.index'))