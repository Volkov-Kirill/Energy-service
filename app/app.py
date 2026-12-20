import os
from flask import Flask, jsonify

app = Flask(__name__)

SERVICE_NAME = os.getenv("SERVICE_NAME", "energy-calculator")
PORT = int(os.getenv("APP_PORT", "8000"))
POWER_LIMIT_KWH = float(os.getenv("POWER_LIMIT_KWH", "10.0"))
API_SECRET = os.getenv("API_SECRET", "")

APPLIANCES = [
    {"device": "Холодильник", "watts": 150, "hours": 24},
    {"device": "Стиральная машина", "watts": 2000, "hours": 1.5},
    {"device": "Компьютер", "watts": 350, "hours": 8},
]


@app.get("/health")
def health():
    return jsonify({
        "status": "ok",
        "service": SERVICE_NAME,
        "secret_configured": bool(API_SECRET)
    }), 200


@app.get("/consumption")
def consumption():
    total_kwh = sum((item["watts"] * item["hours"]) / 1000 for item in APPLIANCES)
    total_kwh = round(total_kwh, 2)
    is_exceeded = total_kwh > POWER_LIMIT_KWH

    return jsonify({
        "service": SERVICE_NAME,
        "devices": APPLIANCES,
        "total_kwh": total_kwh,
        "limit_kwh": POWER_LIMIT_KWH,
        "limit_exceeded": is_exceeded
    }), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=PORT)
