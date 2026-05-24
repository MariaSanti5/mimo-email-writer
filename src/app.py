"""
Flask application for AI Email Writer.
"""
import asyncio
from flask import Flask, request, jsonify, render_template
from core.engine import EmailWriterEngine
from utils.helpers import validate_email_data, get_template

app = Flask(__name__, template_folder="templates")
engine = EmailWriterEngine()


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/generate", methods=["POST"])
def generate_email():
    data = request.get_json()
    is_valid, error = validate_email_data(data)
    if not is_valid:
        return jsonify({"error": error}), 400
    loop = asyncio.new_event_loop()
    try:
        result = loop.run_until_complete(engine.process(data))
        return jsonify(result)
    finally:
        loop.close()


@app.route("/api/templates", methods=["GET"])
def list_templates():
    return jsonify({
        "templates": [
            {"name": name, "preview": tpl[:100]}
            for name, tpl in [
                ("introduction", get_template("introduction")),
                ("followup", get_template("followup")),
                ("thankyou", get_template("thankyou")),
                ("meeting_request", get_template("meeting_request")),
                ("proposal", get_template("proposal")),
            ]
        ]
    })


@app.route("/api/health", methods=["GET"])
def health():
    return jsonify({"status": "healthy", "service": "mimo-email-writer"})


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
