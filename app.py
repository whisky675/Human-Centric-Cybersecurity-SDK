from flask import Flask, render_template, request, jsonify
from model import predict_risk

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():

    data = request.json

    typing_time = float(data.get("typing_time", 0))
    clicks = int(data.get("clicks", 0))
    amount = float(data.get("amount", 0))

    # Optional signals (safe defaults)
    changes = int(data.get("changes", 0))
    new_payee = bool(data.get("new_payee", False))

    risk_score, deviation, signals = predict_risk(
        typing_time,
        clicks,
        amount,
        changes,
        new_payee
    )

    risk_level = "LOW"

    if risk_score >= 5:
        risk_level = "HIGH"
    elif risk_score >= 3:
        risk_level = "MEDIUM"

    return jsonify({
        "risk_score": risk_score,
        "risk_level": risk_level,
        "deviation": round(deviation, 2),
        "signals": signals
    })


if __name__ == "__main__":
    app.run(debug=True)