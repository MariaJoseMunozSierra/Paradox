from flask import Blueprint, jsonify

ranking_bp = Blueprint("ranking", __name__, url_prefix="/api/ranking")

@ranking_bp.route("/", methods=["GET"])
def ver_ranking():
    return jsonify({})