from flask import Flask, request, jsonify, send_from_directory
import os

app = Flask(__name__)

rrr = {
    "clothes": "REUSE",
    "plastic": "RECYCLE",
    "paper": "RECYCLE",
    "glass": "RECYCLE",
    "metal": "RECYCLE",
    "food": "COMPOST",
    "cardboard": "RECYCLE",
    "battery": "HAZARDOUS WASTE",
    "rubber": "REUSE",
    "leaves": "COMPOST"
}

@app.route("/")
def home():
    return send_from_directory(os.path.dirname(os.path.abspath(__file__)), "frontend.html")

@app.route("/suggest", methods=["POST"])
def suggest():
    data = request.get_json(silent=True) or {}
    waste = data.get("waste", "")
    result = []

    for item in waste.lower().split(","):
        item = item.strip()

        if item:
            action = rrr.get(item, "Check proper disposal")
            result.append(item.title() + " -> " + action)

    return jsonify({"suggestions": result})

if __name__ == "__main__":
    app.run(debug=True)
    