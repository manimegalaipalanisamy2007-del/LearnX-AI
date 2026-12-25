from flask import Flask, request, jsonify
from database import create_table, register_student, login_student
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

create_table()

create_table()

@app.route("/")
def home():
    return jsonify({
        "project": "LearnX AI",
        "status": "Running Successfully"
    })

@app.route("/api/register", methods=["POST"])
def register():
    data = request.get_json()

    name = data.get("name")
    email = data.get("email")
    password = data.get("password")

    if not name or not email or not password:
        return jsonify({"message": "All fields are required"}), 400

    success, message = register_student(name, email, password)

    if success:
        return jsonify({"message": message}), 201

    return jsonify({"message": message}), 409


@app.route("/api/login", methods=["POST"])
def login():
    data = request.get_json()

    email = data.get("email")
    password = data.get("password")

    if not email or not password:
        return jsonify({"message": "Enter email and password"}), 400

    if login_student(email, password):
        return jsonify({"message": "Login Successful"}), 200

    return jsonify({"message": "Invalid email or password"}), 401


if __name__ == "__main__":
    app.run(debug=True)
