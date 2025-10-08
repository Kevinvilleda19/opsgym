from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token

auth_bp = Blueprint("auth", __name__)

@auth_bp.post("/login")
def login():
    data = request.get_json() or {}
    email = data.get("email")
    password = data.get("password")
    # MVP stub: accept the demo user
    if email == "demo@opsgym.io" and password == "demo123":
        token = create_access_token(identity={"email": email, "role": "trainee"})
        return jsonify(access_token=token), 200
    return jsonify(message="invalid credentials"), 401
