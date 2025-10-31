from bibliotech import create_app, db
from bibliotech.models import Categoria

app = create_app()

with app.app_context():
    db.create_all()  # cria todas as tabelas

    # cria categorias padrão
    categorias = ["Ficção", "Romance", "Tecnologia", "História", "Ciência"]
    for nome in categorias:
        if not Categoria.query.filter_by(nome=nome).first():
            db.session.add(Categoria(nome=nome))

    db.session.commit()
    print("Banco de dados criado com sucesso na pasta instance!")
