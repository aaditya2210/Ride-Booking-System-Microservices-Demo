from flask import Flask, request, jsonify
import redis
import time

app = Flask(__name__)

def get_redis():
    while True:
        try:
            return redis.Redis(host="pricing-redis", port=6379, decode_responses=True)
        except:
            time.sleep(2)

r = get_redis()

# Preload pricing rules (once)
r.set("base_fare", 50)
r.set("per_km", 10)
r.set("surge_multiplier", 1.0)

@app.route("/health")
def health():
    return {"status": "Pricing Service running"}

@app.route("/pricing/calculate", methods=["POST"])
def calculate_price():
    data = request.json
    distance_km = data["distance"]

    base_fare = float(r.get("base_fare"))
    per_km = float(r.get("per_km"))
    surge = float(r.get("surge_multiplier"))

    fare = (base_fare + distance_km * per_km) * surge

    return jsonify({
        "distance": distance_km,
        "fare": round(fare, 2)
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5003)
