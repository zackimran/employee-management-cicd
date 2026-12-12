
from flask import Flask, jsonify

app = Flask(__name__)

employees = [
    {"id": 1, "name": "Imran", "role": "DevOps Engineer"},
    {"id": 2, "name": "Rahul", "role": "Software Engineer"},
    {"id": 3, "name": "John", "role": "Cloud Engineer"}
]

@app.route("/")
def home():
    return jsonify({
        "message": "Welcome to Employee Management Application",
        "status": "Running"
    })

@app.route("/employees")
def get_employees():
    return jsonify(employees)

@app.route("/health")
def health():
    return jsonify({"status": "healthy"}), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

