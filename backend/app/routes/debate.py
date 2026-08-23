from flask import Blueprint, jsonify

debate_bp = Blueprint("debate", __name__, url_prefix="/api/debate")

@debate_bp.route("/capa/<int:capa_id>/responder", methods=["POST"])
def responder(capa_id):
    return jsonify({"mensaje": "respuesta creada"})