from flask import Flask, request, jsonify
from pymongo import MongoClient
import time
from datetime import datetime

app = Flask(__name__)

def get_db():
    while True:
        try:
            client = MongoClient("mongodb://notification-db:27017/")
            return client["notifications_db"]
        except:
            time.sleep(2)

db = get_db()
notifications = db.notifications

@app.route("/health")
def health():
    return {"status": "Notification Service running"}

@app.route("/notifications", methods=["POST"])
def create_notification():
    data = request.json
    notification = {
        "userId": data["userId"],
        "message": data["message"],
        "type": data.get("type", "INFO"),
        "timestamp": datetime.utcnow()
    }
    notifications.insert_one(notification)
    return {"message": "Notification stored"}

@app.route("/notifications/<int:user_id>")
def get_notifications(user_id):
    result = list(
        notifications.find({"userId": user_id}, {"_id": 0})
    )
    return jsonify(result)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5005)
