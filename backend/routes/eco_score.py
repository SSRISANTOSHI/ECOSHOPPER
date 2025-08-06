from flask import Blueprint, request, jsonify
from services.carbon_api import calculate_impact
from app import mysql

eco_bp = Blueprint("eco", __name__)

@eco_bp.route("/", methods=["POST"])
def get_eco_score():
    data = request.json
    product_info = data.get("product_info")

    if not product_info:
        return jsonify({"error": "Product info required"}), 400

    # Get carbon impact estimation
    impact_data = calculate_impact(product_info)

    # Save score in history table
    cur = mysql.connection.cursor()
    cur.execute(
        "UPDATE history SET eco_score=%s WHERE user_id=%s AND barcode=%s",
        (impact_data["eco_score"], data.get("user_id"), product_info["barcode"])
    )
    mysql.connection.commit()
    cur.close()

    return jsonify(impact_data)
