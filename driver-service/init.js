db = db.getSiblingDB("drivers_db");

db.drivers.insertMany([
  {
    driverId: 2,
    name: "Rahul",
    email: "rahul@gmail.com",
    available: false,
    location: { lat: 19.0760, lng: 72.8777 }
  },
  {
    driverId: 5,
    name: "Harsh",
    email: "harsh@gmail.com",
    available: true,
    location: { lat: 19.0896, lng: 72.8656 }
  },
  {
    driverId: 7,
    name: "Parth",
    email: "parth@gmail.com",
    available: false,
    location: { lat: 19.1000, lng: 72.9000 }
  }
]);
