from flask import Flask, jsonify, request
from database import get_preferences as gp, init_preferences_db, update_preferences as up
from flask_cors import CORS
from database import create_new_conversation, save_message, get_all_conversations, get_conversation


from intel import intelligence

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


@app.route("/preferences/update", methods=["POST"])
def change_preferences():
    data = request.get_json()
    username = data.get("username")
    assistant_name = data.get("assistant_name")
    assistant_personality = data.get("assistant_personality")
    model = data.get("model")

    if not all([username, assistant_name, assistant_personality, model]): # wouldnt come here at all, but just in case
        return jsonify({"error": "All fields are required"}), 400

    up(username, assistant_name, assistant_personality, model)
    return jsonify({"message": "Preferences updated successfully"}), 200

@app.route("/conversations")
def list_convversation():
    return jsonify(get_all_conversations())

@app.route("/conversations/new", mehthods=["POST"])
def new_conversation():
    data = request.get_json()
    title = data.get("title", "New Conversation")
    conversation_id = create_new_conversation(title)
    return jsonify({"conversation_id": conversation_id}), 201





if __name__ == "__main__":
    app.run(debug=True)