from flask import Flask, request, jsonify
from flask_cors import CORS
import random

app = Flask(__name__)
CORS(app)

TEMPLATES = [
    "Bro thought {target} was going to the moon 🚀",
    "Breaking news: {target} believers still coping 💀",
    "{target} chart looks like a cliff dive 📉",
]

ROAST_ENDINGS = [
    "anyway… skill issue 😭",
    "liquidity went brrr 💀",
    "thanks for participating",
]

@app.route("/generate", methods=["POST"])
def generate():
    data = request.json
    target = data.get("target", "BTC")

    hook = random.choice(TEMPLATES).format(target=target)
    ending = random.choice(ROAST_ENDINGS)

    return jsonify({
        "hook": hook,
        "roast": ending,
        "full_text": f"{hook} {ending}"
    })

@app.route("/", methods=["GET"])
def home():
    return "Roast Factory API is running"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
