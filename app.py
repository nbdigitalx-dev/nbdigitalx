import os
from flask import Flask, jsonify, request
import generator

app = Flask(__name__)


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "project": "NBdigitalX AI Video Studio",
        "status": "running",
        "target": "2 videos daily, 60s each, 9:16 vertical"
    })


@app.route("/generate", methods=["POST"])
def generate_video():
    data = request.get_json(silent=True) or {}
    topic = data.get("topic", "दैनिक रोचक विषय")
    result = generator.create_video_job(topic=topic)
    return jsonify(result)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)
