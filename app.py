from flask import Flask, jsonify

app = Flask(__name__)

SUPERPOWERS = [
    {"id": 1, "name": "flight", "description": "The ability to fly"},
    {"id": 2, "name": "super_strength", "description": "Extraordinary physical strength"},
    {"id": 3, "name": "invisibility", "description": "The ability to become invisible"},
    {"id": 4, "name": "telepathy", "description": "The ability to read and project thoughts"},
    {"id": 5, "name": "time_travel", "description": "The ability to move through time"},
]


@app.route("/superpowers", methods=["GET"])
def get_superpowers():
    return jsonify({"superpowers": SUPERPOWERS})


@app.route("/superpowers/<int:superpower_id>", methods=["GET"])
def get_superpower(superpower_id):
    superpower = next((s for s in SUPERPOWERS if s["id"] == superpower_id), None)
    if superpower is None:
        return jsonify({"error": "Superpower not found"}), 404
    return jsonify(superpower)


if __name__ == "__main__":
    app.run(debug=True)
