from flask_login import UserMixin
from datetime import datetime
from bibliotech import db

class Usuario(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(150), nullable=False)
    email = db.Column(db.String(150), unique=True, nullable=False)
    senha = db.Column(db.String(200), nullable=False)
    foto_perfil = db.Column(db.String(100), nullable=True)  # Novo campo para foto de perfil

    # Livros postados pelo usuário
    livros = db.relationship("Livro", backref="usuario", lazy=True)

    # Livros que o usuário já viu
    livros_vistos = db.relationship(
        "Livro",
        secondary="usuario_livro_visto",
        backref=db.backref("usuarios_que_viram", lazy="dynamic"),
        lazy="dynamic"
    )








class Categoria(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(50), nullable=False, unique=True)
    livros = db.relationship("Livro", backref="categoria", lazy=True)

class Livro(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(150), nullable=False)
    ano = db.Column(db.Integer)
    capa = db.Column(db.String(100))
    pdf = db.Column(db.String(100))
    data_criacao = db.Column(db.DateTime, default=datetime.utcnow)
    visualizacoes = db.Column(db.Integer, default=0)
    usuario_id = db.Column(db.Integer, db.ForeignKey("usuario.id"), nullable=False)
    categoria_id = db.Column(db.Integer, db.ForeignKey("categoria.id"), nullable=False)


# Tabela associativa para livros vistos
usuario_livro_visto = db.Table('usuario_livro_visto',
    db.Column('usuario_id', db.Integer, db.ForeignKey('usuario.id')),
    db.Column('livro_id', db.Integer, db.ForeignKey('livro.id'))
)