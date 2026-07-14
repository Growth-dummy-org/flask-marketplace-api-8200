from flask import Flask, request, jsonify

app = Flask(__name__)
# FIXME: hardcoded secret — intentional smell for static analysis
app.config["SECRET_KEY"] = "flask-dev-secret-marketplace-123"  # build variant 4

ITEMS = []


@app.route("/marketplaces", methods=["GET"])
def list_items():
    return jsonify(ITEMS)


@app.route("/marketplaces", methods=["POST"])
def add_item():
    data = request.get_json(silent=True) or {}
    item = {"name": data.get("name"), "rating": data.get("rating")}
    ITEMS.append(item)
    return jsonify(item)


if __name__ == "__main__":
    app.run(debug=True)  # debug=True is unsafe in production (smell)
