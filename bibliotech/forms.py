from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, IntegerField, FileField, SelectField
from wtforms.validators import DataRequired, Email, EqualTo, Length, ValidationError
from bibliotech.models import Usuario
from flask_wtf.file import FileField, FileAllowed


class FormCriarConta(FlaskForm):
    username = StringField("Username", validators=[DataRequired()])
    email = StringField("Email", validators=[DataRequired(), Email()])
    senha = PasswordField("Senha", validators=[DataRequired(), Length(6, 20)])
    confirmacao_senha = PasswordField("Confirmar senha", validators=[DataRequired(), EqualTo("senha")])

    # Campo de upload de foto de perfil
    foto_perfil = FileField("Foto de Perfil",
                            validators=[FileAllowed(['jpg', 'png', 'jpeg'], 'Apenas imagens são permitidas!')])

    botao_confirmacao = SubmitField("Criar conta")

    def validate_email(self, email):
        usuario = Usuario.query.filter_by(email=email.data).first()
        if usuario:
            raise ValidationError("Email já cadastrado!")


class FormLogin(FlaskForm):
    email = StringField("Email", validators=[DataRequired(), Email()])
    senha = PasswordField("Senha", validators=[DataRequired()])
    botao_confirmacao = SubmitField("Fazer Login")

    def validate_email(self, email):
        usuario = Usuario.query.filter_by(email=email.data).first()
        if not usuario:
            raise ValidationError("Email não encontrado!")

class FormLivro(FlaskForm):
    titulo = StringField("Título", validators=[DataRequired()])
    ano = IntegerField("Ano", validators=[DataRequired()])
    capa = FileField("Capa", validators=[DataRequired()])
    pdf = FileField("PDF", validators=[DataRequired()])
    categoria = SelectField("Categoria", coerce=int, validators=[DataRequired()])
    botao_confirmacao = SubmitField("Cadastrar Livro")
