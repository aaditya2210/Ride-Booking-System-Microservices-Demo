from flask import Flask, jsonify
import mysql.connector
import time

app = Flask(__name__)

def get_db_connection():
    while True:
        try:
            return mysql.connector.connect(
                host="user-db",
                user="root",
                password="root",
                database="users_db"
            )
        except:
            time.sleep(2)

db = get_db_connection()
cursor = db.cursor(dictionary=True)

@app.route("/health", methods=["GET"])
def health():
    return {"status": "User Service is running"}

@app.route("/users", methods=["GET"])
def get_all_users():
    cursor.execute("SELECT * FROM users")
    return jsonify(cursor.fetchall())

@app.route("/users/<int:user_id>", methods=["GET"])
def get_user(user_id):
    cursor.execute("SELECT * FROM users WHERE id=%s", (user_id,))
    user = cursor.fetchone()
    if user:
        return jsonify(user)
    return {"error": "User not found"}, 404

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
