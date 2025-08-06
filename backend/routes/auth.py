from flask import Blueprint, request, jsonify
from passlib.hash import bcrypt
from extensions import mysql  # import from extensions, not app

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/register", methods=["POST"])
def register():
    data = request.json
    hashed_password = bcrypt.hash(data["password"])
    cursor = mysql.connection.cursor()
    cursor.execute(
        "INSERT INTO users (username, password) VALUES (%s, %s)",
        (data["username"], hashed_password)
    )
    mysql.connection.commit()
    return jsonify({"message": "User registered"}), 201

@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.json
    cursor = mysql.connection.cursor()
    cursor.execute("SELECT password FROM users WHERE username=%s", (data["username"],))
    row = cursor.fetchone()
    if row and bcrypt.verify(data["password"], row[0]):
        return jsonify({"message": "Login successful"}), 200
    return jsonify({"message": "Invalid credentials"}), 401
