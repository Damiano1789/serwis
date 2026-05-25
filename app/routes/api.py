from flask import Blueprint, jsonify, current_app

api_bp = Blueprint("api", __name__)


def success(data=None, message="OK", status=200):
    return jsonify({"success": True, "message": message, "data": data}), status


def error(message="Error", status=400):
    return jsonify({"success": False, "message": message, "data": None}), status


def db_required(f):
    """Decorator - returns 503 if database is disabled."""
    from functools import wraps
    @wraps(f)
    def decorated(*args, **kwargs):
        if not current_app.config["DATABASE_ENABLED"]:
            return error("Database is disabled", 503)
        return f(*args, **kwargs)
    return decorated


@api_bp.route("/health", methods=["GET"])
def health():
    if not current_app.config["DATABASE_ENABLED"]:
        return success({"database": "disabled", "status": "running"})

    try:
        from app import db
        db.session.execute(db.text("SELECT 1"))
        db_status = "ok"
    except Exception as e:
        db_status = str(e)

    return success({"database": db_status, "status": "running"})


@api_bp.route("/users", methods=["GET"])
@db_required
def get_users():
    from app.models.user import User
    users = User.query.all()
    return success([u.to_dict() for u in users])


@api_bp.route("/users/<int:user_id>", methods=["GET"])
@db_required
def get_user(user_id):
    from app.models.user import User
    user = User.query.get_or_404(user_id)
    return success(user.to_dict())


@api_bp.route("/users", methods=["POST"])
@db_required
def create_user():
    from flask import request
    from app import db
    from app.models.user import User

    data = request.get_json()
    if not data or not data.get("username") or not data.get("email"):
        return error("username i email są wymagane")

    if User.query.filter_by(email=data["email"]).first():
        return error("Email już istnieje", 409)

    user = User(username=data["username"], email=data["email"])
    db.session.add(user)
    db.session.commit()
    return success(user.to_dict(), "Użytkownik utworzony", 201)


@api_bp.route("/users/<int:user_id>", methods=["DELETE"])
@db_required
def delete_user(user_id):
    from app import db
    from app.models.user import User

    user = User.query.get_or_404(user_id)
    db.session.delete(user)
    db.session.commit()
    return success(message="Użytkownik usunięty")
