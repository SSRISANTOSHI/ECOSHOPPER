from flask import Blueprint, request, jsonify
from services.openfood_api import get_alternatives

alt_bp = Blueprint("alt", __name__)

@alt_bp.route("/", methods=["POST"])
def suggest_alternatives():
    data = request.json
    product_name = data.get("product_name")

    if not product_name:
        return jsonify({"error": "Product name is required"}), 400

    alternatives = get_alternatives(product_name)
    return jsonify({"alternatives": alternatives})
