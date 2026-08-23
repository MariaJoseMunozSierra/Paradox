from flask import Blueprint, jsonify, request
from app.datos import paradojas, buscar_paradoja_por_id
from app.models.paradoja import Paradoja, Capa

paradoja_bp = Blueprint("paradoja", __name__, url_prefix="/api/paradojas")


@paradoja_bp.route("/", methods=["GET"])
def listar():
    return jsonify([p.to_dict() for p in paradojas])


@paradoja_bp.route("/<int:paradoja_id>", methods=["GET"])
def detalle(paradoja_id):
    paradoja = buscar_paradoja_por_id(paradoja_id)
    if paradoja is None:
        return jsonify({"error": "Paradoja no encontrada"}), 404
    return jsonify(paradoja.to_dict())


@paradoja_bp.route("/", methods=["POST"])
def crear():
    datos = request.get_json()
    titulo = datos.get("titulo")
    statement = datos.get("statement")
    categoria = datos.get("categoria")
    creador_id = datos.get("creador_id")
    capas_texto = datos.get("capas", [])

    if not titulo or not statement or not categoria or not creador_id:
        return jsonify({"error": "Faltan datos obligatorios"}), 400

    if len(statement) > 300:
        return jsonify({"error": "El statement no puede superar 300 caracteres"}), 400

    if len(capas_texto) < 2:
        return jsonify({"error": "Se necesitan al menos 2 capas"}), 400

    nueva_paradoja = Paradoja(titulo, statement, categoria, creador_id)
    for i, pregunta in enumerate(capas_texto, start=1):
        nueva_paradoja.capas.append(Capa(pregunta, i))

    paradojas.append(nueva_paradoja)
    return jsonify(nueva_paradoja.to_dict()), 201