from flask import Flask, Response, jsonify, request, stream_with_context, send_from_directory
from database import get_preferences as gp, init_preferences_db, update_preferences as up
from flask_cors import CORS
from database import create_new_conversation, save_message, get_all_conversations, get_conversation
import json


from intel import intelligence

app = Flask(__name__)
app.config["SEND_FILE_MAX_AGE_DEFAULT"] = 0

@app.after_request
def disable_cache(response):
    response.headers["Cache-Control"] = "no-store"
    return response

# Port 5000 is commonly occupied by macOS AirPlay Receiver. Keep the local
# development API on 5001 so the frontend can reach Flask reliably.
CORS(app, origins="*")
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

@app.route("/conversations/new", methods=["POST"])
def new_conversation():
    data = request.get_json()
    title = data.get("title", "New Conversation")
    conversation_id = create_new_conversation(title)
    return jsonify({"conversation_id": conversation_id}), 201

@app.route("/conversations/<int:conversation_id>")
def load_conversation(conversation_id):
    conversation = get_conversation(conversation_id)
    if not conversation["conversation"]:
        return jsonify({"error": "Conversation not found"}), 404
    return jsonify(conversation), 200


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()

    conversation_id = data.get("conversation_id")
    message = data.get("message")

    if not message or not conversation_id:
        return jsonify({"error": "Missing data"}), 400

    if not any(c["id"] == conversation_id
               for c in get_all_conversations()):
        return jsonify({"error": "Conversation not found"}), 404

    def generate_response():
        chunks = []
        try:
            for chunk in intelligence(message, conversation_id):
                chunks.append(chunk)
                yield chunk
            save_message(conversation_id, message, "".join(chunks))
        except Exception as e:
            yield f"\nError: {e}"

    return Response(
        stream_with_context(generate_response()),
        mimetype="text/plain",
        headers={"X-Accel-Buffering": "no", "Cache-Control": "no-cache"}
    )

@app.route("/meta")
def tell_everything():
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

@app.route("/generated/<filename>")
def generate_image(filename):
    return send_from_directory("generated", filename)

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5001, debug=True)
