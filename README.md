# 🚗 Ride Booking Microservices System  
## Hybrid Architecture (REST + gRPC)

---

## 📌 Project Overview

This project is a **Ride Booking Microservices System** inspired by platforms like Uber.

It demonstrates:

- 🧩 Microservices Architecture  
- 🌐 REST APIs (Client ↔ System)  
- ⚡ gRPC (Service ↔ Service communication)  
- 🐳 Dockerized services  
- 🗄 Independent databases per service  
- 🔀 NGINX API Gateway  

---

# 🏗️ Architecture Overview

## 🔥 Hybrid Communication Model

| Layer | Protocol |
|--------|----------|
| Client → API Gateway | REST |
| API Gateway → Services | REST |
| Service ↔ Service | gRPC |

---

## 📊 High-Level Flow Chart

```
                    ┌─────────────────────┐
                    │   Client (Postman)  │
                    └──────────┬──────────┘
                               │ REST
                               ▼
                    ┌─────────────────────┐
                    │       NGINX         │
                    │    API Gateway      │
                    └──────────┬──────────┘
                               │ REST
      ┌────────────────────────┼────────────────────────┐
      ▼                        ▼                        ▼
┌────────────┐        ┌──────────────┐         ┌──────────────┐
│ User Svc   │        │ Driver Svc   │         │ Pricing Svc  │
│ (MySQL)    │        │ (MongoDB)    │         │ (Redis)      │
└────────────┘        └──────────────┘         └──────────────┘
                               │
                               ▼
                     ┌──────────────────┐
                     │ Ride Matching    │
                     │ Service (Redis)  │
                     └─────────┬────────┘
                               │ gRPC
                               ▼
                     ┌──────────────────┐
                     │ Payment Service  │
                     │ (MySQL)          │
                     └─────────┬────────┘
                               ▼
                     ┌──────────────────┐
                     │ Notification     │
                     │ Service (Mongo)  │
                     └──────────────────┘
```

---

# 🧠 Microservice Dependency Structure

| Service | Depends On |
|----------|------------|
| User Service | None |
| Driver Service | None |
| Pricing Service | None |
| Ride Matching Service | Driver Service |
| Payment Service | Ride Matching Service (via gRPC) |
| Notification Service | Payment Service (business flow) |

---

# 🛠 Tech Stack

### Backend
- Python (Flask)
- gRPC
- Protocol Buffers

### Databases
- MySQL
- MongoDB
- Redis

### Infrastructure
- Docker
- Docker Compose
- NGINX (API Gateway)

---

# 📂 Project Structure

```
Ride_Booking_System/
│
├── user-service/
├── driver-service/
├── ride-matching-service/
├── payment-service/
├── pricing-service/
├── notification-service/
│
├── proto/
│   └── ride.proto
│
├── nginx/
│   └── nginx.conf
│
└── docker-compose.yml
```

---

# 🔁 Communication Design

## 1️⃣ REST (External Communication)

Used for:
- Client → NGINX
- NGINX → Services

Example:
```
POST /ride/request
POST /payments
GET /users
```

---

## 2️⃣ gRPC (Internal Communication)

Used for:
- Payment Service → Ride Matching Service

### Why gRPC?
- High performance
- Strong typing
- Binary serialization
- Efficient internal calls

---

# 🧾 gRPC Contract (`proto/ride.proto`)

```proto
syntax = "proto3";

package ride;

service RideService {
  rpc GetRide (RideRequest) returns (RideResponse);
}

message RideRequest {
  string ride_id = 1;
}

message RideResponse {
  string rider_id = 1;
  string driver_id = 2;
  string status = 3;
}
```

---

# ⚙️ How to Run the Project

## 🔹 1️⃣ Clone the repository

```bash
git clone https://github.com/your-username/ride-booking-system.git
cd ride-booking-system
```

---

## 🔹 2️⃣ Build and Start Services

```bash
docker-compose down -v
docker-compose build --no-cache
docker-compose up
```

---

## 🔹 3️⃣ Verify Running Containers

```bash
docker ps
```

You should see all services running.

---

# 🧪 Testing with Postman

### Base URL:
```
http://localhost:8080
```

---

## 🔹 Step 1: Request Ride

```
POST /ride/request
```

Body:
```json
{
  "riderId": 1
}
```

---

## 🔹 Step 2: Make Payment

```
POST /payments
```

Body:
```json
{
  "rideId": "PASTE_RIDE_ID",
  "userId": 1,
  "amount": 150
}
```

Internally:
```
Payment Service → gRPC → Ride Matching Service
```

---

# 🔍 How to Verify gRPC is Working

Stop Ride Matching:

```bash
docker stop <ride-matching-container-name>
```

Now call `/payments`.

You should receive a gRPC UNAVAILABLE error.

---

# 🚀 Key Features Implemented

- Microservices architecture
- API Gateway with NGINX
- REST-based external APIs
- gRPC-based internal communication
- Independent databases
- Dockerized services
- Service isolation
- Fault-tolerant payment validation

---

# 📈 Design Principles Followed

- Loose Coupling
- High Cohesion
- Independent Deployability
- API Contract-Based Communication

---

# 🏁 Final Architecture Summary

| Layer | Technology |
|--------|-----------|
| API Gateway | NGINX |
| External Communication | REST |
| Internal Communication | gRPC |
| Databases | MySQL, MongoDB, Redis |
| Containerization | Docker |

---

# 👨‍💻 Author

Aaditya Gandhi  
MCA – Microservices Architecture Project
