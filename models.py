from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from datetime import datetime,timezone

db=SQLAlchemy()

class User(UserMixin, db.Model):
    __tablename__="users"

    user_id=db.Column(db.Integer,primary_key=True)
    user_name=db.Column(db.String(50),nullable=False,unique=True)
    user_email=db.Column(db.String(50),nullable=False, unique=True)
    user_password=db.Column(db.String(60),nullable=False)
    user_role=db.Column(db.String(20),nullable=False,default="user")
    user_status=db.Column(db.String(20),nullable=False,default="pending")

    user_bookings=db.relationship("Booking",backref="user",lazy=True)
    assigned_trecks=db.relationship("Treck",backref="user",lazy=True)

    def __repr__(self):
        return f"<User('{self.user_name}','{self.user_email}','{self.user_role}','{self.user_status}')>"

class Treck(db.Model):
    __tablename__="trecks"
    treck_id=db.Column(db.Integer, primary_key=True)
    treck_name=db.Column(db.String(100), nullable=False, unique=True)
    treck_location=db.Column(db.String(200), nullable=False)
    treck_difficulty=db.Column(db.String(150),nullable=False)
    treck_duration=db.Column(db.String(50),nullable=False)
    treck_price=db.Column(db.Integer,nullable=False)
    assigned_staff_id=db.Column(db.Integer,db.ForeignKey("users.user_id"),nullable=False,)
    treck_status = db.Column(db.String(20), nullable=False, default="Pending")
    available_slots=db.Column(db.Integer)
    start_date=db.Column(db.DateTime, nullable=False)
    end_date=db.Column(db.DateTime, nullable=False)

    treck_booking=db.relationship("Booking",backref="treck",lazy=True)

    def __repr__(self):
        return f"<Treck('{self.treck_name}','{self.treck_location}','{self.treck_difficulty}','{self.treck_price}','{self.treck_duration}','{self.assigned_staff_id}','{self.treck_status}','{self.available_slots}','{self.start_date}','{self.end_date})>"
    
class Booking(db.Model):
    __tablename__="books"

    book_id=db.Column(db.Integer,primary_key=True)
    user_id=db.Column(db.Integer,db.ForeignKey("users.user_id"),nullable=False)
    treck_id=db.Column(db.Integer,db.ForeignKey("trecks.treck_id"),nullable=False)
    book_date=db.Column(db.DateTime,nullable=False)
    book_status=db.Column(db.String(20),nullable=False,default="Booked")

    def __repr__(self):
        return f"<Booking('{self.user_id}','{self.treck_id}','{self.book_date}','{self.book_status}')>"
