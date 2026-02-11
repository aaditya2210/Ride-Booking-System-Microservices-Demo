db = db.getSiblingDB("notifications_db");

db.notifications.insertOne({
  userId: 1,
  message: "Welcome to Ride Booking System",
  type: "INFO",
  timestamp: new Date()
});
