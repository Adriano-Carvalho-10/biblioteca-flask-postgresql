from flask import Flask, render_template, request, redirect, url_for, flash
from config import Config
from models import db, Categoria, Livro

app = Flask(__name__)
app.config.from_object(Config)
db.init_app(app)

with app.app_context():
    db.create_all()  # cria as tabelas automaticamente caso não existam


# ---------------------------------------------------------
# HOME / LISTAGEM DE LIVROS (READ)
# ---------------------------------------------------------
@app.route("/")
def index():
    livros = Livro.query.order_by(Livro.titulo).all()
    return render_template("index.html", livros=livros)


# ---------------------------------------------------------
# CREATE - novo livro
# ---------------------------------------------------------
@app.route("/novo-livro", methods=["GET", "POST"])
def novo_livro():
    if request.method == "POST":
        livro = Livro(
            titulo=request.form["titulo"],
            autor=request.form["autor"],
            ano_publicacao=request.form.get("ano_publicacao") or None,
            isbn=request.form.get("isbn"),
            disponivel=True if request.form.get("disponivel") == "on" else False,
            categoria_id=request.form["categoria_id"],
        )
        db.session.add(livro)
        db.session.commit()
        flash("Livro cadastrado com sucesso!")
        return redirect(url_for("index"))

    categorias = Categoria.query.order_by(Categoria.nome).all()
    return render_template("novo_livro.html", categorias=categorias)


# ---------------------------------------------------------
# UPDATE - editar livro
# ---------------------------------------------------------
@app.route("/editar-livro/<int:livro_id>", methods=["GET", "POST"])
def editar_livro(livro_id):
    livro = Livro.query.get_or_404(livro_id)

    if request.method == "POST":
        livro.titulo = request.form["titulo"]
        livro.autor = request.form["autor"]
        livro.ano_publicacao = request.form.get("ano_publicacao") or None
        livro.isbn = request.form.get("isbn")
        livro.disponivel = True if request.form.get("disponivel") == "on" else False
        livro.categoria_id = request.form["categoria_id"]

        db.session.commit()
        flash("Livro atualizado com sucesso!")
        return redirect(url_for("index"))

    categorias = Categoria.query.order_by(Categoria.nome).all()
    return render_template("editar_livro.html", livro=livro, categorias=categorias)


# ---------------------------------------------------------
# DELETE - excluir livro
# ---------------------------------------------------------
@app.route("/excluir-livro/<int:livro_id>")
def excluir_livro(livro_id):
    livro = Livro.query.get_or_404(livro_id)
    db.session.delete(livro)
    db.session.commit()
    flash("Livro excluído com sucesso!")
    return redirect(url_for("index"))


# ---------------------------------------------------------
# CATEGORIAS (necessário para popular o <select> dos livros)
# ---------------------------------------------------------
@app.route("/categorias")
def categorias():
    lista = Categoria.query.order_by(Categoria.nome).all()
    return render_template("categorias.html", categorias=lista)


@app.route("/nova-categoria", methods=["GET", "POST"])
def nova_categoria():
    if request.method == "POST":
        categoria = Categoria(
            nome=request.form["nome"],
            descricao=request.form.get("descricao"),
        )
        db.session.add(categoria)
        db.session.commit()
        flash("Categoria cadastrada com sucesso!")
        return redirect(url_for("categorias"))

    return render_template("nova_categoria.html")


@app.route("/excluir-categoria/<int:categoria_id>")
def excluir_categoria(categoria_id):
    categoria = Categoria.query.get_or_404(categoria_id)
    db.session.delete(categoria)
    db.session.commit()
    flash("Categoria excluída com sucesso!")
    return redirect(url_for("categorias"))


if __name__ == "__main__":
    app.run(debug=True)
