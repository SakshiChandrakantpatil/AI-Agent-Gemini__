from flask import Flask, request, jsonify
import os
from agent import SummarizationAgent

app = Flask(__name__)

API_KEY = os.getenv("GOOGLE_API_KEY")

agent = SummarizationAgent(API_KEY)

@app.route("/")
def home():
    return "AI Summarization Agent is running!"

@app.route("/summarize", methods=["POST"])
def summarize():
    data = request.json

    if not data or "text" not in data:
        return jsonify({"error": "Please provide 'text' in request body"}), 400

    text = data["text"]

    try:
        summary = agent.summarize(text)
        return jsonify({
            "input": text,
            "summary": summary
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)