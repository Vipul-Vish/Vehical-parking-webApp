from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class User(db.Model):


    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)
    fullname = db.Column(db.String(100), nullable=False)
    address = db.Column(db.String(255), nullable=False)
    pincode = db.Column(db.String(8), nullable=False)
    type = db.Column(db.String(), default='general')


class Parkinglot(db.Model):

    id = db.Column(db.Integer, primary_key=True)
    prime_location_name = db.Column(db.String(100), nullable=False)
    price = db.Column(db.Float, nullable=False)
    address = db.Column(db.String(255), nullable=False)
    pincode = db.Column(db.String(8), nullable=False)
    maximum_number_of_spots = db.Column(db.Integer, nullable=False)
    spots = db.relationship('Parkingspot', backref='lot', lazy=True)

class Parkingspot(db.Model):

    id = db.Column(db.Integer, primary_key=True,  autoincrement=True)
    lot_id = db.Column(db.Integer, db.ForeignKey('parkinglot.id'), nullable=False)
    status = db.Column(db.String(20), nullable=False, default="A")
    address=db.Column(db.String(50), nullable=False)

class Reserveparkingspot(db.Model):

    id = db.Column(db.Integer, primary_key=True)
    spot_id = db.Column(db.Integer, db.ForeignKey('parkingspot.id'), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    lot_id = db.Column(db.Integer, nullable=False)
    user_vehical_no = db.Column(db.String(20), nullable=False)
    parking_timestamp = db.Column(db.DateTime, nullable=False)
    leaving_timestamp = db.Column(db.DateTime, nullable=True)
    parking_cost_per_unit_time = db.Column(db.Float, nullable=False)
    spot = db.relationship('Parkingspot')
