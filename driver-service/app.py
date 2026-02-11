from flask import Flask, jsonify, request
from pymongo import MongoClient
import time

app = Flask(__name__)

def get_db():
    while True:
        try:
            client = MongoClient("mongodb://driver-db:27017/")
            return client["drivers_db"]
        except:
            time.sleep(2)

db = get_db()
drivers = db.drivers

@app.route("/health")
def health():
    return {"status": "Driver Service running"}

@app.route("/drivers/available")
def available_drivers():
    result = list(drivers.find({"available": True}, {"_id": 0}))
    return jsonify(result)

@app.route("/drivers/<int:driver_id>/location", methods=["PUT"])
def update_location(driver_id):
    data = request.json
    drivers.update_one(
        {"driverId": driver_id},
        {"$set": {"location": data}}
    )
    return {"message": "Location updated"}

@app.route("/drivers/<int:driver_id>/status", methods=["PUT"])
def update_status(driver_id):
    data = request.json
    drivers.update_one(
        {"driverId": driver_id},
        {"$set": {"available": data["available"]}}
    )
    return {"message": "Status updated"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)
