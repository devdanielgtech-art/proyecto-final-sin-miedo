from flask import Flask
from app.extensions import db, migrate, login_manager, csrf
from app.config import Config
import os

# IMPORTAR BCRYPT DIRECTAMENTE
from flask_bcrypt import Bcrypt
bcrypt = Bcrypt()

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    
    # Crear carpetas necesarias
    os.makedirs(app.config.get('UPLOAD_FOLDER', 'app/static/uploads'), exist_ok=True)
    
    # Inicializar extensiones
    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)
    bcrypt.init_app(app)
    csrf.init_app(app)
    
    # User loader
    from app.models import User
    
    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))
    
    # Registrar blueprints
    from app.auth.routes import auth_bp
    from app.routes.main import main_bp
    from app.routes.denuncias import denuncias_bp
    from app.routes.admin import admin_bp
    from app.routes.recursos import recursos_bp
    from app.routes.circulos import circulos_bp
    from app.routes.mapa import mapa_bp
    from app.routes.foro import foro_bp
    from app.routes.api import api_bp
    
    app.register_blueprint(auth_bp)
    app.register_blueprint(main_bp)
    app.register_blueprint(denuncias_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(recursos_bp)
    app.register_blueprint(circulos_bp)
    app.register_blueprint(mapa_bp)
    app.register_blueprint(foro_bp)
    app.register_blueprint(api_bp)
    
    # Crear tablas y usuario admin
    with app.app_context():
        db.create_all()
        
        from app.models import User
        
        admin = User.query.filter_by(username='daniel').first()
        if not admin:
            admin = User(
                username='daniel',
                password=bcrypt.generate_password_hash('123456').decode('utf-8'),
                role='admin',
                zona='El Alto'
            )
            db.session.add(admin)
            db.session.commit()
            print("=" * 50)
            print("Usuario admin creado:")
            print("  Usuario: daniel")
            print("  Contraseña: 123456")
            print("=" * 50)
    
    return app