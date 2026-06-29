from flask import render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, login_required
from app.extensions import db
from app.auth import auth_bp
from app.models import User
from flask_bcrypt import Bcrypt

bcrypt = Bcrypt()

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        zona = request.form.get('zona')
        telefono = request.form.get('telefono')
        es_voluntario = request.form.get('es_voluntario') == 'on'
        habilidades = request.form.get('habilidades')
        
        user = User.query.filter_by(username=username).first()
        if user:
            flash('El nombre de usuario ya existe', 'danger')
            return redirect(url_for('auth.register'))
        
        hashed_password = bcrypt.generate_password_hash(password).decode('utf-8')
        user = User(
            username=username,
            email=email,
            password=hashed_password,
            zona=zona,
            telefono=telefono,
            is_volunteer=es_voluntario,
            volunteer_skills=habilidades if es_voluntario else None
        )
        
        db.session.add(user)
        db.session.commit()
        
        flash('Usuario registrado exitosamente', 'success')
        return redirect(url_for('auth.login'))
    
    return render_template('auth/register.html')

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        user = User.query.filter_by(username=username).first()
        
        if user and bcrypt.check_password_hash(user.password, password):
            login_user(user)
            flash('Bienvenido a Sin Miedo', 'success')
            return redirect(url_for('main.index'))
        else:
            flash('Usuario o contraseña incorrectos', 'danger')
    
    return render_template('auth/login.html')

@auth_bp.route('/logout')
@login_required
def logout():
    logout_user()
    flash('Sesion cerrada', 'info')
    return redirect(url_for('auth.login'))