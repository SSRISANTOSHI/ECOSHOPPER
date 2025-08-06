@scan_bp.route("/product", methods=["POST"])
def scan_product():
    data = request.json
    barcode = data.get("barcode")

    if not barcode:
        return jsonify({"error": "Barcode is required"}), 400

    try:
        response = requests.get(f"{Config.OPENFOOD_API}/{barcode}.json", timeout=5)
        product_data = response.json()

        if "product" not in product_data or not product_data["product"]:
            return jsonify({"error": "Product not found in Open Food Facts"}), 404

        return jsonify(product_data["product"]), 200

    except requests.RequestException as e:
        return jsonify({"error": "Failed to fetch data from Open Food Facts", "details": str(e)}), 500
