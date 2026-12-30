
import os
import uuid

from flask import (
    Flask,
    render_template,
    request,
    jsonify,
    session,
    send_from_directory
)
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY")

api_key = os.getenv("GROQ_API_KEY")

if not app.secret_key or not api_key:
    raise ValueError("Check your .env file")

# Groq API connection
client = OpenAI(
    api_key=api_key,
    base_url="https://api.groq.com/openai/v1"
)

conversations = {}


@app.route("/")
def home():
    return render_template("index.html")


# PWA Service Worker
@app.route("/sw.js")
def service_worker():
    response = send_from_directory("static", "sw.js")
    response.headers["Service-Worker-Allowed"] = "/"
    response.headers["Cache-Control"] = "no-cache"
    return response


@app.route("/chat", methods=["POST"])
def chat():
    try:
        data = request.get_json() or {}
        message = data.get("message", "").strip()

        if not message:
            return jsonify({"error": "Enter a message"}), 400

        chat_id = session.get("chat_id")

        if not chat_id:
            chat_id = str(uuid.uuid4())
            session["chat_id"] = chat_id

        history = conversations.get(chat_id, [])

        history.append({
            "role": "user",
            "content": message
        })

        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                {
                    "role": "system",
                    "content": "You are a friendly AI assistant. Answer clearly and simply."
                },
                *history[-12:]
            ]
        )

        reply = response.choices[0].message.content

        history.append({
            "role": "assistant",
            "content": reply
        })

        conversations[chat_id] = history[-12:]

        return jsonify({"reply": reply})

    except Exception as e:
        app.logger.exception("Groq API error")
        return jsonify({"error": str(e)}), 500


@app.route("/clear", methods=["POST"])
def clear_chat():
    chat_id = session.get("chat_id")

    if chat_id:
        conversations.pop(chat_id, None)

    return jsonify({"message": "Chat cleared"})


if __name__ == "__main__":
    app.run(debug=True)
