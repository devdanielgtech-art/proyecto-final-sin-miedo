from flask import render_template, Blueprint, redirect, url_for, flash, request
from flask_login import login_required, current_user
from app.extensions import db
from app.models import Circulo, MiembroCirculo

circulos_bp = Blueprint('circulos', __name__, url_prefix='/circulos')

@circulos_bp.route('/')
@login_required
def index():
    # Obtener círculos del usuario
    mis_circulos = MiembroCirculo.query.filter_by(user_id=current_user.id, activo=True).all()
    
    # Obtener todos los círculos públicos (para mostrar sugerencias)
    todos_circulos = Circulo.query.filter_by(activo=True).all()
    
    return render_template('circulos/index.html', 
                         mis_circulos=mis_circulos,
                         todos_circulos=todos_circulos)

@circulos_bp.route('/crear', methods=['GET', 'POST'])
@login_required
def crear():
    if request.method == 'POST':
        nombre = request.form.get('nombre')
        descripcion = request.form.get('descripcion')
        zona = request.form.get('zona')
        nivel_confianza = request.form.get('nivel_confianza', 'medio')
        
        if not nombre:
            flash('El nombre del círculo es obligatorio', 'danger')
            return redirect(url_for('circulos.crear'))
        
        # Crear círculo
        circulo = Circulo(
            nombre=nombre,
            descripcion=descripcion,
            zona=zona,
            nivel_confianza=nivel_confianza,
            creador_id=current_user.id
        )
        
        db.session.add(circulo)
        db.session.commit()
        
        # Agregar al creador como coordinador
        miembro = MiembroCirculo(
            user_id=current_user.id,
            circulo_id=circulo.id,
            rol='coordinador'
        )
        db.session.add(miembro)
        db.session.commit()
        
        flash(f'¡Círculo "{nombre}" creado exitosamente!', 'success')
        flash(f'Código de acceso: {circulo.codigo_acceso}', 'info')
        return redirect(url_for('circulos.index'))
    
    return render_template('circulos/crear.html')

@circulos_bp.route('/unirse', methods=['POST'])
@login_required
def unirse():
    codigo = request.form.get('codigo_acceso')
    
    if not codigo:
        flash('Ingresa un código de acceso', 'warning')
        return redirect(url_for('circulos.index'))
    
    # Buscar círculo por código
    circulo = Circulo.query.filter_by(codigo_acceso=codigo.upper(), activo=True).first()
    
    if not circulo:
        flash('Código de círculo no válido', 'danger')
        return redirect(url_for('circulos.index'))
    
    # Verificar si ya es miembro
    existe = MiembroCirculo.query.filter_by(
        user_id=current_user.id,
        circulo_id=circulo.id
    ).first()
    
    if existe:
        flash('Ya eres miembro de este círculo', 'info')
        return redirect(url_for('circulos.index'))
    
    # Unirse al círculo
    miembro = MiembroCirculo(
        user_id=current_user.id,
        circulo_id=circulo.id,
        rol='miembro'
    )
    db.session.add(miembro)
    db.session.commit()
    
    flash(f'¡Te has unido al círculo "{circulo.nombre}"!', 'success')
    return redirect(url_for('circulos.index'))

@circulos_bp.route('/salir/<int:id>')
@login_required
def salir(id):
    miembro = MiembroCirculo.query.filter_by(user_id=current_user.id, circulo_id=id).first()
    
    if not miembro:
        flash('No eres miembro de este círculo', 'warning')
        return redirect(url_for('circulos.index'))
    
    # Si es coordinador, asignar nuevo coordinador o desactivar
    if miembro.rol == 'coordinador':
        # Buscar otro miembro para ser coordinador
        otro_miembro = MiembroCirculo.query.filter(
            MiembroCirculo.circulo_id == id,
            MiembroCirculo.user_id != current_user.id,
            MiembroCirculo.activo == True
        ).first()
        
        if otro_miembro:
            otro_miembro.rol = 'coordinador'
            flash('Has transferido la coordinación a otro miembro', 'info')
        else:
            # Si no hay otros miembros, desactivar el círculo
            circulo = Circulo.query.get(id)
            if circulo:
                circulo.activo = False
                flash('El círculo ha sido desactivado porque no quedan miembros', 'warning')
    
    # Salir del círculo
    miembro.activo = False
    db.session.commit()
    
    flash('Has salido del círculo', 'info')
    return redirect(url_for('circulos.index'))

@circulos_bp.route('/detalle/<int:id>')
@login_required
def detalle(id):
    circulo = Circulo.query.get_or_404(id)
    
    # Verificar si el usuario es miembro
    es_miembro = MiembroCirculo.query.filter_by(
        user_id=current_user.id,
        circulo_id=id,
        activo=True
    ).first()
    
    if not es_miembro:
        flash('No eres miembro de este círculo', 'danger')
        return redirect(url_for('circulos.index'))
    
    # Obtener miembros
    miembros = MiembroCirculo.query.filter_by(circulo_id=id, activo=True).all()
    
    return render_template('circulos/detalle.html', 
                         circulo=circulo, 
                         miembros=miembros,
                         es_miembro=es_miembro)

@circulos_bp.route('/compartir/<int:id>')
@login_required
def compartir(id):
    circulo = Circulo.query.get_or_404(id)
    
    # Verificar si es miembro
    es_miembro = MiembroCirculo.query.filter_by(
        user_id=current_user.id,
        circulo_id=id,
        activo=True
    ).first()
    
    if not es_miembro:
        flash('No eres miembro de este círculo', 'danger')
        return redirect(url_for('circulos.index'))
    
    return render_template('circulos/compartir.html', circulo=circulo)