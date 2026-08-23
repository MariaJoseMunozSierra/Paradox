from flask import Blueprint, jsonify, request
from app.datos import usuarios
from app.models.usuario import Usuario

auth_bp = Blueprint("auth", __name__, url_prefix="/api/auth")


@auth_bp.route("/registro", methods=["POST"])
def registro():
    datos = request.get_json()
    username = datos.get("username")
    password = datos.get("password")
    escuela = datos.get("escuela")

    if not username or not password or not escuela:
        return jsonify({"error": "Faltan datos"}), 400

    if any(u.username == username for u in usuarios):
        return jsonify({"error": "Ese usuario ya existe"}), 400

    nuevo_usuario = Usuario(username, password, escuela)
    usuarios.append(nuevo_usuario)
    return jsonify(nuevo_usuario.to_dict()), 201


@auth_bp.route("/login", methods=["POST"])
def login():
    datos = request.get_json()
    username = datos.get("username")
    password = datos.get("password")

    usuario = next((u for u in usuarios if u.username == username), None)

    if usuario is None or usuario.password != password:
        return jsonify({"error": "Usuario o contraseña incorrectos"}), 401

    return jsonify(usuario.to_dict())


@auth_bp.route("/perfil/<int:usuario_id>", methods=["GET"])
def perfil(usuario_id):
    usuario = next((u for u in usuarios if u.id == usuario_id), None)
    if usuario is None:
        return jsonify({"error": "Usuario no encontrado"}), 404
    return jsonify(usuario.to_dict())