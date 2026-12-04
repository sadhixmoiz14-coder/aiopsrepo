from flask import Flask, jsonify

app = Flask(__name__)


def calculate_total(price, tax):
    return price + tax


@app.route("/")
def home():
    return jsonify({
        "message": "AI DevOps Application Running",
        "status": "SUCCESS"
    })


@app.route("/total")
def total():
    result = calculate_total(100, 10)

    return jsonify({
        "total": result
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
