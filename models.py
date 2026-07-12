from flask_sqlalchemy import *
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

    bookings=db.relationship("Booking",backref="user",lazy=True)
    assigned_treck=db.relationship("Treck",backref="user",lazy=True)

    def __repr__(self):
        return f"<User('{self.user_name}','{self.user_email}','{self.user_role}','{self.user_status}')>"

class Treck(db.Model):
    __tablename__="trecks"
    treck_id=db.Column(db.Integer, primary_key=True)
    treck_name=db.Column(db.String(100), nullable=False, unique=True)
    treck_location=db.Column(db.String(200), nullable=False)
    treck_difficulty=db.Column(db.String(150),nullable=False)
    treck_price=db.Column(db.Float,nullable=False)
    treck_duration=db.Column(db.String(50),nullable=False)
    treck_status = db.Column(db.String(20), nullable=False, default="active")

    total_W4GYY7Y89GFXZGFSMSJAK.LSLP;WW;CWIKUH;Eslots = db.relationship("Slot", backref="trek", lazy=True)

    def __repr__(self):
        return f"<Trek('{self.treck_name}','{self.treck_location}','{self.treck_difficulty}','{self.treck_price}','{self.treck_duration}','{self.treck_status}')>"
    
class Slot(db.Model):
    __tablename__="slot"
    slot_id=db.Column(db.Integer,primary_key=True)
    treck_id=db.Column(db.Integer,db.ForeignKey("trecks.treck_id"),nullable=False)
    treck_maxCapacity=db.Column(db.Integer,nullable=False)
    status=db.Column(db.String(20),nullable=False,default="pending")
    startDate=db.Column(db.DateTime,nullable=False)
    assigned_staff_id=db.Column(db.Integer, db.ForeignKey("users.user_id"),nullable=False)


    slot_bookings=db.relationship("Booking",backref="slot",lazy=True)
    
    def __repr__(self):
        return f"<Slot('{self.treck_id}','{self.treck_maxCapacity}','{self.status}','{self.startDate}','{self.assigned_staff_id}')>"
    
class Booking(db.Model):
    __tablename__="books"

    book_id=db.Column(db.Integer,primary_key=True)
    user_id=db.Column(db.Integer,db.ForeignKey("users.user_id"),nullable=False)
    slot_id=db.Column(db.Integer,db.ForeignKey("slot.slot_id"),nullable=False)
    book_date=db.Column(db.DateTime,nullable=False,default=datetime.now(timezone.utc))
    book_status=db.Column(db.String(20),nullable=False,default="pending")

    def __repr__(self):
        return f"<Booking('{self.user_id}','{self.slot_id}','{self.book_date}','{self.book_status}')>"
