from flask import Flask, jsonify
from database import get_preferences as gp, init_preferences_db
from flask_cors import CORS

app = Flask(__name__)
CORS(app, origins=["http://localhost:3000"])
init_preferences_db()  # Initialize the preferences database on startup


@app.route("/health")
def health_check():
    return "OK", 200

@app.route("/preferences")
def get_preferences():
    # get preferences from the database and format them as JSON
    preferences = gp()
    if not preferences:
        return jsonify({"error": "Preferences not found"}), 404

    username = preferences.get("username", "User")
    assistant_name = preferences.get("assistant_name", "Star Mind")
    assistant_personality = preferences.get("assistant_personality", "Friendly and helpful")
    model = preferences.get("model", "qwen2.5")

    return jsonify({
        "username": username,
        "assistant_name": assistant_name,
        "assistant_personality": assistant_personality,
        "model": model
    }), 200

if __name__ == "__main__":
    app.run(debug=True)