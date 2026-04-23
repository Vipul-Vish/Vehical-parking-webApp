from flask import Flask, request, render_template, redirect, flash, url_for, session
from flask import current_app as app
from models.model import *
from sqlalchemy import or_
from collections import defaultdict
from datetime import datetime, timedelta



@app.route("/")
def home():
    return render_template("home.html")


@app.route("/login", methods=["GET","POST"])
def login():
    if request.method=="POST":
        email=request.form["email"]
        pwd=request.form.get("pwd")
        this_user = User.query.filter_by(email=email).first()
        if this_user:
            if this_user.password==pwd:
                if this_user.type=="admin":
                    return redirect("/admin")
                else:
                    return redirect(f"/dashboard/{this_user.id}")
            else:
                return "password is wrong"
        else:
            return "user not exist"
        
    return render_template("login.html")


@app.route("/register", methods=["GET","POST"])
def register():
    if request.method=="POST":
        email = request.form.get("email")
        pwd=request.form.get("pwd")
        fullname=request.form.get("fullname")
        address=request.form.get("address")
        pin =request.form.get("pin")
        user_email=User.query.filter_by(email=email).first()
        if user_email:
            return "you already exist"
        else:
            user=User(email=email,password=pwd,fullname=fullname,address=address,pincode=pin)
            db.session.add(user)
            db.session.commit()
        return render_template("user_dash.html",this_user=user)
    return render_template("register.html")


@app.route("/admin")
def admin():
    this_user = User.query.filter_by(type="admin").first()
    lots = Parkinglot.query.all()

    structured_lots = []
    for lot in lots:
        spots = Parkingspot.query.filter_by(lot_id=lot.id).filter(
            or_(Parkingspot.status == "A", Parkingspot.status == "O")).all()
        structured_lots.append({
            "lot_id": lot.id,
            "spots": spots,
        })

    return render_template("admin_dashboard.html",this_user=this_user, lots=structured_lots)


@app.route("/dashboard/<int:user_id>")
def dashboard(user_id):
    this_user =User.query.get(user_id)
    reservations = Reserveparkingspot.query.filter_by(user_id=user_id, leaving_timestamp=None).order_by(Reserveparkingspot.parking_timestamp.desc()).all()


    return render_template("user_dash.html", this_user=this_user, reservations=reservations)



@app.route("/new_lot", methods=["GET","POST"])
def new_lots():
    if request.method=="POST":
        locationname=request.form.get("locationname")
        address=request.form.get("address")
        pin=request.form.get("pin")
        price=request.form.get("price")
        maxspot = int(request.form.get("maxspot"))
        new_lot=Parkinglot(prime_location_name=locationname,address=address,pincode=pin,price=price,maximum_number_of_spots=maxspot)
        db.session.add(new_lot)
        db.session.flush()
        for _ in range(maxspot):
            new_spot = Parkingspot(lot_id=new_lot.id,address=new_lot.address, status='A')
            db.session.add(new_spot)

        db.session.commit()
        return redirect("/admin")
    return render_template("new_lot.html")


@app.route("/request_spot/<int:user_id>")
def availble_lot_spot(user_id):
    this_user = User.query.filter_by(id=user_id).first()
    all_lots = Parkinglot.query.all()
    data = []

    for lot in all_lots:
        available_count = Parkingspot.query.filter_by(lot_id=lot.id, status='A').count()
        if available_count > 0:
            data.append({
                'lot_id': lot.id,
                'address': lot.address,
                'available_spots': available_count
            })

    return render_template("request_spot.html", this_user=this_user, data=data)



@app.route("/book_spots/<int:lot_id>/<int:user_id>")
def book_spot(lot_id,user_id):
    this_user=User.query.filter_by(id=user_id)
    spot = Parkingspot.query.filter_by(lot_id=lot_id, status='A').first()
    return render_template("book_spot.html", spot_id=spot.id, lot_id=lot_id, user_id=user_id,this_user=this_user) 





@app.route("/edit_lots/<int:lot_id>", methods=["GET", "POST"])
def edit_lot(lot_id):
    lot = Parkinglot.query.get_or_404(lot_id)

    if request.method == "POST":
        # Update lot info
        lot.prime_location_name = request.form.get("locationname")
        lot.address = request.form.get("address")
        lot.pin = request.form.get("pin")
        lot.price = float(request.form.get("pricePerHour"))
        lot.maximum_number_of_spots = int(request.form.get("maxspots"))

        db.session.flush()  # Ensure address update is available

        # ⭐ Update spot address too
        all_spots = Parkingspot.query.filter_by(lot_id=lot.id).all()
        for spot in all_spots:
            spot.address = lot.address

        db.session.commit()
        return redirect("/admin")

    return render_template("edit_lots.html", lot=lot)



@app.route("/user")
def user():
    this_user=User.query.filter_by(type="admin").first()
    data=User.query.filter(User.type !="admin").all()
    return render_template("view_user.html",this_user=this_user,data=data)


@app.route("/confirm_booking", methods=["POST"])
def confirm_booking():
    if request.method == "POST":
        spot_id = request.form.get("spot_id")
        lot_id = request.form.get("lot_id")
        user_id = request.form.get("user_id")
        vehicleno = request.form.get("vehicleno")

        this_user = User.query.get(user_id)
        spot = Parkingspot.query.get(spot_id)
        lot = Parkinglot.query.get(lot_id)

        if spot and spot.status == "A":
            # Update spot status
            spot.status = "O"
            # Create reservation record
            reservation = Reserveparkingspot(
                spot_id=spot.id,
                lot_id=lot.id,
                user_vehical_no=vehicleno,
                user_id=user_id,
                parking_timestamp=datetime.now(),
                leaving_timestamp=None,
                parking_cost_per_unit_time=lot.price
            )
            
            # Save to database
            db.session.add(reservation)
            db.session.commit()
            return redirect(url_for('dashboard', user_id=user_id,this_user=this_user))



@app.route("/spot_detail/<int:lot_id>/<int:spot_id>")
def spot_details(lot_id,spot_id):
    this_user=User.query.filter_by(type="admin").first()
    spot=Parkingspot.query.get(spot_id)
    if spot.status=="O":
       reservation = Reserveparkingspot.query.filter_by(spot_id=spot_id,leaving_timestamp=None).first()
       return render_template("spot_details.html",spot_id=spot.id,
       lot_id=lot_id,
        users_id=reservation.user_id,
        vehicle_no=reservation.user_vehical_no,
        entry_date=reservation.parking_timestamp.strftime('%Y-%m-%d'),
        parking_cost=reservation.parking_cost_per_unit_time,this_user=this_user)
    else:
        return "Data Not Available"

@app.route("/release_spot/<int:spot_id>")
def release_spot(spot_id):
    reservation = Reserveparkingspot.query.get(spot_id)
    releasing_time = datetime.now()

    # Calculate duration
    parking_time = reservation.parking_timestamp
    duration_seconds = (releasing_time - parking_time).total_seconds()
    duration_hour = duration_seconds / 3600
    cost_per_hour = reservation.parking_cost_per_unit_time

    total_cost = duration_hour * cost_per_hour

    return render_template(
        'release_spot.html',
        spot_id=reservation.spot_id,
        user_vehical_no=reservation.user_vehical_no,
        parking_timestamp=parking_time.strftime('%Y-%m-%d %H:%M'),
        releasing_time=releasing_time.strftime('%Y-%m-%d %H:%M'),
        total_cost=total_cost,
        users_id=reservation.user_id
    )


@app.route('/confirm_release/<int:spot_id>', methods=['POST'])
def confirm_release(spot_id):
    reservation = Reserveparkingspot.query.filter_by(spot_id=spot_id, leaving_timestamp=None).first()

    
    # Update release time
    releasing_time = datetime.now()
    reservation.leaving_timestamp = releasing_time

    # Update spot status
    spot = Parkingspot.query.get(reservation.spot_id)
    spot.status = 'A'

    # Tell SQLAlchemy to commit both changes
    db.session.add(reservation)
    db.session.add(spot)
    db.session.commit()

    return redirect(f'/dashboard/{reservation.user_id}')


@app.route('/delete_lot/<int:lot_id>')
def delete_lot(lot_id):
    lot = Parkinglot.query.get_or_404(lot_id)

    if all(spot.status == "A" for spot in lot.spots):

        for spot in lot.spots:
            db.session.delete(spot)

        db.session.delete(lot)
        db.session.commit()
        return redirect('/admin')
    else:
        return "Cannot delete this lot."









