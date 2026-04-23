## Parking Reservation System 

A dynamic Flask-based web application designed for effortless parking management and reservation. Whether you're an admin or a user, this system simplifies the way parking works.

## Key Features
## Model

User -- Store user information, authentication, and role
Parkinglot -- Represents a parking lot with location and price
ParkingSpot -- Individual spots within a lot, with status(O/A)
Reserveparkingspot -- Track bookings, timestamps, and vehicle details.



## User Portal
 - Registration/Login --- Secure access using email and password.

   Quick Spot Allocation: Automatically assigns the first available spot in a selected lot.

   Update Parking Spot Details ON Dahboard:

   The Price of  every Spot is in Hours . 

   User Can find Every Available Spot . 

   can’t select a parking spot.

  Time Tracking: Records both entry and exit timestamps.


 ## Admin Dashboard
        Admin: Added during initial database setup.

        Lot Management: Create, edit, or delete parking lots. (Delete only if all spots are empty)

        Auto Spot Generation: Spots created based on lot’s maximum capacity.

        Monitor Spot Status: View parked vehicle details if the spot is occupied.

        View Users: List of all registered users.

        Analytics Dashboard: Visual charts summarizing parking lot usage.


## Tech Usage


Layer -----	Technology
Backend	 ----- Flask + SQLAlchemy
Frontend  --------	HTML/CSS Templates
Database	----  SQLite / SQL DB
Styling	------ Bootstrap 


## User Types
    general → Regular parking user

    admin → Privileged user with system access


## How to Run
 ## for Admin setup follow these instruction
1-- In VS Code install python 
2--- write python and press enter
3 -- from app import * - press enter
4 -- db.create_all() - then press enter
5 -- user1=User(email="admin@gmail.com",password="1234",fullname="vipul",address="varansi",pincode="123456",type="admin") and press enter
6 -- db.session.add(user1) and press enter
7 -- db.session.commit() then press enter
8 -- exit() 

## after setup admin 

Run this Code -- python3 app.py 
Visit --- http://localhost:5000 to use the app.


## upcomming feature

 Admin and User Can view Summary Chart