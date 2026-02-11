from flask import Flask, request, jsonify
import redis
import requests
import uuid
import time
import grpc
from concurrent import futures
import ride_pb2
import ride_pb2_grpc

app = Flask(__name__)

# ---------- Redis Connection ----------
def get_redis():
    while True:
        try:
            return redis.Redis(
                host="ride-redis",
                port=6379,
                decode_responses=True
            )
        except:
            time.sleep(2)

r = get_redis()

DRIVER_SERVICE_URL = "http://driver-service:5001"

# ---------- REST APIs ----------

@app.route("/health")
def health():
    return {"status": "Ride Matching Service running"}

@app.route("/ride/request", methods=["POST"])
def request_ride():
    data = request.json
    rider_id = data["riderId"]

    # Call Driver Service (REST)
    resp = requests.get(f"{DRIVER_SERVICE_URL}/drivers/available")
    drivers = resp.json()

    if not drivers:
        return {"error": "No drivers available"}, 404

    driver = drivers[0]
    ride_id = str(uuid.uuid4())

    ride_data = {
        "riderId": str(rider_id),
        "driverId": str(driver["driverId"]),
        "status": "ASSIGNED"
    }

    # Store in Redis HASH
    r.hset(f"ride:{ride_id}", mapping=ride_data)

    return jsonify({
        "rideId": ride_id,
        "driverId": driver["driverId"],
        "status": "ASSIGNED"
    })

@app.route("/ride/<ride_id>")
def get_ride_rest(ride_id):
    data = r.hgetall(f"ride:{ride_id}")
    if not data:
        return {"error": "Ride not found"}, 404
    return jsonify(data)


# ---------- gRPC SERVER ----------

class RideService(ride_pb2_grpc.RideServiceServicer):
    def GetRide(self, request, context):
        data = r.hgetall(f"ride:{request.ride_id}")

        if not data:
            context.abort(grpc.StatusCode.NOT_FOUND, "Ride not found")

        return ride_pb2.RideResponse(
            rider_id=data["riderId"],
            driver_id=data["driverId"],
            status=data["status"]
        )


def start_grpc_server():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    ride_pb2_grpc.add_RideServiceServicer_to_server(RideService(), server)
    server.add_insecure_port("[::]:50051")
    server.start()
    print("gRPC server started on port 50051")
    server.wait_for_termination()


# ---------- Start Both Servers ----------

if __name__ == "__main__":
    import threading

    grpc_thread = threading.Thread(target=start_grpc_server)
    grpc_thread.daemon = True
    grpc_thread.start()

    app.run(host="0.0.0.0", port=5002)
