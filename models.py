from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class Categoria(db.Model):
    __tablename__ = "categoria"

    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(80), nullable=False, unique=True)
    descricao = db.Column(db.String(255))

    # Relacionamento 1:N -> uma categoria tem vários livros
    livros = db.relationship("Livro", backref="categoria", lazy=True)

    def __repr__(self):
        return f"<Categoria {self.nome}>"


class Livro(db.Model):
    __tablename__ = "livro"

    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(150), nullable=False)
    autor = db.Column(db.String(120), nullable=False)
    ano_publicacao = db.Column(db.Integer)
    isbn = db.Column(db.String(20))
    disponivel = db.Column(db.Boolean, default=True)

    categoria_id = db.Column(db.Integer, db.ForeignKey("categoria.id"), nullable=False)

    def __repr__(self):
        return f"<Livro {self.titulo}>"
