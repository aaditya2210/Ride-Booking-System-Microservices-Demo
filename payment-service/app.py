from flask import Flask, request
import mysql.connector
import grpc
import ride_pb2
import ride_pb2_grpc

app = Flask(__name__)

def get_db():
    return mysql.connector.connect(
        host="payment-db",
        user="root",
        password="root",
        database="payments_db"
    )

def get_ride_via_grpc(ride_id):
    channel = grpc.insecure_channel("ride-matching-service:50051")
    stub = ride_pb2_grpc.RideServiceStub(channel)
    response = stub.GetRide(
        ride_pb2.RideRequest(ride_id=ride_id)
    )
    return response

@app.route("/payments", methods=["POST"])
def make_payment():
    data = request.json
    ride_id = data["rideId"]

    # Validate ride via gRPC
    try:
        ride = get_ride_via_grpc(ride_id)
    except grpc.RpcError as e:
        return {"error": e.details()}, 400

    if ride.status != "ASSIGNED":
        return {"error": "Ride not assigned"}, 400

    # DB connection per request
    db = get_db()
    cursor = db.cursor()

    cursor.execute(
        "INSERT INTO payments (ride_id, user_id, amount, status) VALUES (%s,%s,%s,%s)",
        (ride_id, data["userId"], data["amount"], "SUCCESS")
    )
    db.commit()

    return {"message": "Payment successful"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5004)
