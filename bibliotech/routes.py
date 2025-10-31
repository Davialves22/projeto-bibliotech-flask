import os
from flask import Blueprint, render_template, redirect, url_for, flash, request, send_from_directory, current_app
from flask_login import login_user, login_required, logout_user, current_user
from werkzeug.utils import secure_filename
from bibliotech import db, bcrypt, login_manager
from bibliotech.forms import *
from bibliotech.models import *

routes_bp = Blueprint('routes', __name__)

# Configuração do login manager
@login_manager.user_loader
def load_user(user_id):
    return Usuario.query.get(int(user_id))

# PÁGINA INICIAL
@routes_bp.route('/')
def index():
    recentes = Livro.query.order_by(Livro.data_criacao.desc()).all()
    mais_vistos = Livro.query.order_by(Livro.visualizacoes.desc()).all()
    return render_template("index.html", recentes=recentes, mais_vistos=mais_vistos)

# CADASTRO DE USUÁRIO
@routes_bp.route("/cadastro", methods=["GET","POST"])
def cadastro():
    form = FormCriarConta()
    if form.validate_on_submit():
        senha_hash = bcrypt.generate_password_hash(form.senha.data).decode("utf-8")
        usuario = Usuario(username=form.username.data, email=form.email.data, senha=senha_hash)
        db.session.add(usuario)
        db.session.commit()
        flash("Conta criada com sucesso! Faça login.", "success")
        return redirect(url_for("routes.login"))
    return render_template("cadastro_usuario.html", form=form)

# LOGIN
@routes_bp.route("/login", methods=["GET","POST"])
def login():
    form = FormLogin()
    if form.validate_on_submit():
        usuario = Usuario.query.filter_by(email=form.email.data).first()
        if usuario and bcrypt.check_password_hash(usuario.senha, form.senha.data):
            login_user(usuario)
            flash("Login realizado com sucesso!", "success")
            return redirect(url_for("routes.index"))
        else:
            flash("Email ou senha incorretos.", "danger")
    return render_template("login.html", form=form)

# LOGOUT
@routes_bp.route("/logout")
@login_required
def logout():
    logout_user()
    flash("Você saiu da conta.", "info")
    return redirect(url_for("routes.index"))

# CADASTRO DE LIVRO
@routes_bp.route("/cadastrar_livro", methods=["GET", "POST"])
@login_required
def cadastrar_livro():
    form = FormLivro()
    form.categoria.choices = [(c.id, c.nome) for c in Categoria.query.all()]

    if form.validate_on_submit():
        # Caminho para salvar os arquivos dentro de static/uploads
        upload_path = os.path.join(current_app.root_path, "static", "uploads")
        os.makedirs(upload_path, exist_ok=True)

        # Arquivos com nomes seguros
        capa_filename = secure_filename(form.capa.data.filename)
        pdf_filename = secure_filename(form.pdf.data.filename)

        # Salvar arquivos
        form.capa.data.save(os.path.join(upload_path, capa_filename))
        form.pdf.data.save(os.path.join(upload_path, pdf_filename))

        # Criar registro do livro
        livro = Livro(
            titulo=form.titulo.data,
            ano=form.ano.data,
            capa=capa_filename,
            pdf=pdf_filename,
            usuario_id=current_user.id,
            categoria_id=form.categoria.data
        )
        db.session.add(livro)
        db.session.commit()

        flash("Livro cadastrado com sucesso!", "success")
        return redirect(url_for("routes.index"))

    return render_template("cadastrar_livro.html", form=form)

# LER LIVRO
@routes_bp.route("/ler/<int:livro_id>")
def ler_livro(livro_id):
    livro = Livro.query.get_or_404(livro_id)
    livro.visualizacoes += 1
    db.session.commit()
    return render_template("ler_livro.html", livro=livro)

# BAIXAR LIVRO
@routes_bp.route("/baixar/<filename>")
def baixar_livro(filename):
    upload_path = os.path.join(current_app.root_path, "static", "uploads")
    return send_from_directory(upload_path, filename, as_attachment=True)

# PAGINA DE PERFIL
@routes_bp.route('/perfil/<int:usuario_id>')
def perfil(usuario_id):
    usuario = Usuario.query.get_or_404(usuario_id)

    # Livros postados pelo usuário
    livros_postados = usuario.livros

    # Livros vistos pelo usuário
    livros_vistos = usuario.livros_vistos.all()

    return render_template(
        'perfil.html',
        usuario=usuario,
        livros_postados=livros_postados,
        livros_vistos=livros_vistos
    )
