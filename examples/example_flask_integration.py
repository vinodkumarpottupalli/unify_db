"""
Example 5: Using unify_db with Web Application (Flask example)
Shows how to integrate unify_db in a Flask web app.
"""

from flask import Flask, jsonify, request
from unify_db import DatabaseFactory, DatabaseConfig, DatabaseType

app = Flask(__name__)

# Initialize database connector
db_config = DatabaseConfig(
    db_type=DatabaseType.SQLITE,
    database="app.db",
)

db_connector = DatabaseFactory.create(db_config)

# Connect once at startup
db_connector.connect()

@app.route("/users", methods=["GET"])
def get_users():
    """Retrieve all users."""
    try:
        users = db_connector.select("users")
        return jsonify({"status": "success", "data": users})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

@app.route("/users", methods=["POST"])
def create_user():
    """Create a new user."""
    try:
        data = request.get_json()
        count = db_connector.insert("users", data)
        return jsonify({"status": "success", "inserted": count}), 201
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

@app.route("/users/<int:user_id>", methods=["PUT"])
def update_user(user_id):
    """Update a user."""
    try:
        data = request.get_json()
        count = db_connector.update("users", data, {"id": user_id})
        return jsonify({"status": "success", "updated": count})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

@app.route("/users/<int:user_id>", methods=["DELETE"])
def delete_user(user_id):
    """Delete a user."""
    try:
        count = db_connector.delete("users", {"id": user_id})
        return jsonify({"status": "success", "deleted": count})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

@app.teardown_appcontext
def close_db(error):
    """Close database connection on app shutdown."""
    db_connector.disconnect()

if __name__ == "__main__":
    app.run(debug=True)
