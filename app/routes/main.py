from flask import Blueprint, render_template

main_bp = Blueprint("main", __name__)

# -------------------------------------------------------
# Dodaj nową stronę: wystarczy dodać nowy dekorator route
# i plik HTML w templates/ - nawigacja aktualizuje się sama
# -------------------------------------------------------

PAGES = [
    {"name": "Home", "endpoint": "main.index", "url": "/"},
    {"name": "About", "endpoint": "main.about", "url": "/about"},
    # {"name": "Nowa strona", "endpoint": "main.nowa", "url": "/nowa"},
]


def get_nav():
    """Zwraca listę stron do nawigacji - używana w każdym widoku."""
    return PAGES


@main_bp.context_processor
def inject_nav():
    """Automatycznie wstrzykuje nawigację do każdego szablonu."""
    return {"nav_pages": get_nav()}


@main_bp.route("/")
def index():
    return render_template("index.html", title="Home")


@main_bp.route("/about")
def about():
    return render_template("about.html", title="About")


# Przykład nowej strony - odkomentuj i dodaj about.html
# @main_bp.route("/nowa")
# def nowa():
#     return render_template("nowa.html", title="Nowa strona")
