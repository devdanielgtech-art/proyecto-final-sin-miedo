from datetime import datetime, date
from flask_login import UserMixin
from app.extensions import db
import secrets
import string

class User(db.Model, UserMixin):
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=True)
    password = db.Column(db.String(200), nullable=False)
    role = db.Column(db.String(20), default='user')
    is_active = db.Column(db.Boolean, default=True)
    zona = db.Column(db.String(100))
    telefono = db.Column(db.String(20))
    is_volunteer = db.Column(db.Boolean, default=False)
    volunteer_skills = db.Column(db.String(200))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    denuncias = db.relationship('Denuncia', backref='usuario', lazy=True)
    circulos = db.relationship('MiembroCirculo', backref='usuario', lazy=True)
    foros = db.relationship('ForoPost', backref='autor', lazy=True)
    
    def __repr__(self):
        return f'<User {self.username}>'

class Denuncia(db.Model):
    __tablename__ = 'denuncias'
    
    id = db.Column(db.Integer, primary_key=True)
    codigo_seguimiento = db.Column(db.String(15), unique=True, nullable=False)
    tipo_incidente = db.Column(db.String(50), nullable=False)
    nivel_urgencia = db.Column(db.String(20), nullable=False, default='medio')
    descripcion = db.Column(db.Text, nullable=False)
    ubicacion = db.Column(db.String(200))
    latitud = db.Column(db.Float)
    longitud = db.Column(db.Float)
    fecha_incidente = db.Column(db.DateTime)
    fecha_denuncia = db.Column(db.DateTime, default=datetime.utcnow)
    estado = db.Column(db.String(20), default='pendiente')
    es_anonima = db.Column(db.Boolean, default=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)
    consejos_ia = db.Column(db.Text)
    guia_accion = db.Column(db.Text)
    evidencia = db.Column(db.String(200))
    riesgo_evaluado = db.Column(db.String(20))
    
    def __init__(self, **kwargs):
        super(Denuncia, self).__init__(**kwargs)
        if not self.codigo_seguimiento:
            self.codigo_seguimiento = self.generar_codigo()
    
    @staticmethod
    def generar_codigo():
        caracteres = string.ascii_uppercase + string.digits
        return 'EA-' + str(datetime.now().year) + '-' + ''.join(secrets.choice(caracteres) for _ in range(6))
    
    def __repr__(self):
        return f'<Denuncia {self.codigo_seguimiento}>'

class Circulo(db.Model):
    __tablename__ = 'circulos'
    
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    descripcion = db.Column(db.Text)
    zona = db.Column(db.String(100))
    creador_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    activo = db.Column(db.Boolean, default=True)
    codigo_acceso = db.Column(db.String(10), unique=True)
    nivel_confianza = db.Column(db.String(20), default='medio')
    
    miembros = db.relationship('MiembroCirculo', backref='circulo', lazy=True)
    
    def __init__(self, **kwargs):
        super(Circulo, self).__init__(**kwargs)
        if not self.codigo_acceso:
            self.codigo_acceso = self.generar_codigo()
    
    @staticmethod
    def generar_codigo():
        caracteres = string.ascii_uppercase + string.digits
        return 'CP-' + ''.join(secrets.choice(caracteres) for _ in range(6))

class MiembroCirculo(db.Model):
    __tablename__ = 'miembros_circulo'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    circulo_id = db.Column(db.Integer, db.ForeignKey('circulos.id'))
    rol = db.Column(db.String(20), default='miembro')
    fecha_union = db.Column(db.DateTime, default=datetime.utcnow)
    activo = db.Column(db.Boolean, default=True)

class Recurso(db.Model):
    __tablename__ = 'recursos'
    
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    tipo = db.Column(db.String(50))
    descripcion = db.Column(db.Text)
    direccion = db.Column(db.String(200))
    telefono = db.Column(db.String(20))
    latitud = db.Column(db.Float)
    longitud = db.Column(db.Float)
    categoria = db.Column(db.String(50))
    horario = db.Column(db.String(100))
    activo = db.Column(db.Boolean, default=True)
    
    def __repr__(self):
        return f'<Recurso {self.nombre}>'

class Noticia(db.Model):
    __tablename__ = 'noticias'
    
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(200), nullable=False)
    contenido = db.Column(db.Text, nullable=False)
    imagen = db.Column(db.String(200))
    fecha = db.Column(db.DateTime, default=datetime.utcnow)
    activo = db.Column(db.Boolean, default=True)

class ForoPost(db.Model):
    __tablename__ = 'foro_posts'
    
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(200), nullable=False)
    contenido = db.Column(db.Text, nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)
    es_anonimo = db.Column(db.Boolean, default=True)
    fecha = db.Column(db.DateTime, default=datetime.utcnow)
    moderado = db.Column(db.Boolean, default=False)
    activo = db.Column(db.Boolean, default=True)
    
    respuestas = db.relationship('ForoRespuesta', backref='post', lazy=True)

class ForoRespuesta(db.Model):
    __tablename__ = 'foro_respuestas'
    
    id = db.Column(db.Integer, primary_key=True)
    contenido = db.Column(db.Text, nullable=False)
    post_id = db.Column(db.Integer, db.ForeignKey('foro_posts.id'))
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)
    es_anonimo = db.Column(db.Boolean, default=True)
    fecha = db.Column(db.DateTime, default=datetime.utcnow)
    activo = db.Column(db.Boolean, default=True)

class Estadistica(db.Model):
    __tablename__ = 'estadisticas'
    
    id = db.Column(db.Integer, primary_key=True)
    fecha = db.Column(db.Date, default=date.today)
    total_denuncias = db.Column(db.Integer, default=0)
    denuncias_atendidas = db.Column(db.Integer, default=0)
    denuncias_resueltas = db.Column(db.Integer, default=0)
    total_circulos = db.Column(db.Integer, default=0)
    total_voluntarios = db.Column(db.Integer, default=0)

class LogActividad(db.Model):
    __tablename__ = 'logs_actividad'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)
    accion = db.Column(db.String(100))
    ip = db.Column(db.String(45))
    fecha = db.Column(db.DateTime, default=datetime.utcnow)