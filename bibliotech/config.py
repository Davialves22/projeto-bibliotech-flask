import os

class Config:
    SECRET_KEY = "e85c8ede78483f3659f96991f107c440"
    SQLALCHEMY_DATABASE_URI = "sqlite:///{}".format(os.path.join(os.path.abspath("instance"), "biblioteca.db"))
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    UPLOAD_FOLDER = os.path.join(os.path.abspath("bibliotech/static"), "uploads")
    PERFIL_FOLDER = os.path.join(os.path.abspath("bibliotech/static/uploads"), "perfil" )
    PDF_FOLDER = os.path.join(os.path.abspath("bibliotech/static/uploads"), "livros" )

    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16 MB
