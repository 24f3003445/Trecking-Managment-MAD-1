# seed.py
from app import app
from models import db, User, Treck
from werkzeug.security import generate_password_hash
from datetime import datetime

with app.app_context():
    # Optional: wipe existing sample data first, so re-running doesn't duplicate
    db.session.query(Treck).delete()
    #db.session.query(User).filter(User.user_role != "admin").delete()
    db.session.commit()

  
    # --- Sample Staff ---
   
    staff1 = User.query.filter_by(user_email="ak@example.com").first()
    if not staff1:
        staff1 = User(
            user_name="Ashok Kumar",
            user_email="ak@example.com",
            user_password=generate_password_hash("ak123"),
            user_role="staff",
            user_status="pending"   # test pending staff 
        )
        db.session.add(staff1)
        db.session.commit()

    staff2 = User.query.filter_by(user_email="ps@example.com").first()
    if not staff2:
        staff2 = User(
            user_name="Priya Sharma",
            user_email="ps@example.com",
            user_password=generate_password_hash("ps123"),
            user_role="staff",
            user_status="approved"
        )
        db.session.add(staff2)
        db.session.commit()

    staff3 = User.query.filter_by(user_email="rv@example.com").first()
    if not staff3:
        staff3 = User(
            user_name="Rahul Verma",
            user_email="rv@example.com",
            user_password=generate_password_hash("rv123"),
            user_role="staff",
            user_status="approved"
        )
        db.session.add(staff3)
        db.session.commit()

    staff4 = User.query.filter_by(user_email="sp@example.com").first()
    if not staff4:
        staff4 = User(
            user_name="Sneha Patel",
            user_email="sp@example.com",
            user_password=generate_password_hash("sp123"),
            user_role="staff",
            user_status="approved"
        )
        db.session.add(staff4)
        db.session.commit()

    staff5 = User.query.filter_by(user_email="as@example.com").first()
    if not staff5:
        staff5 = User(
            user_name="Amit Singh",
            user_email="as@example.com",
            user_password=generate_password_hash("as123"),
            user_role="staff",
            user_status="pending"
        )
        db.session.add(staff5)
        db.session.commit()

    staff6 = User.query.filter_by(user_email="kr@example.com").first()
    if not staff6:
        staff6 = User(
            user_name="Kavita Reddy",
            user_email="kr@example.com",
            user_password=generate_password_hash("kr123"),
            user_role="staff",
            user_status="approved"
        )
        db.session.add(staff6)
        db.session.commit()

    staff7 = User.query.filter_by(user_email="vd@example.com").first()
    if not staff7:
        staff7 = User(
            user_name="Vikram Desai",
            user_email="vd@example.com",
            user_password=generate_password_hash("vd123"),
            user_role="staff",
            user_status="approved"
        )
        db.session.add(staff7)
        db.session.commit()

    staff8 = User.query.filter_by(user_email="ng@example.com").first()
    if not staff8:
        staff8 = User(
            user_name="Neha Gupta",
            user_email="ng@example.com",
            user_password=generate_password_hash("ng123"),
            user_role="staff",
            user_status="blacklisted"  # Example of a blacklisted staff member
        )
        db.session.add(staff8)
        db.session.commit()

    staff9 = User.query.filter_by(user_email="rj@example.com").first()
    if not staff9:
        staff9 = User(
            user_name="Rohan Joshi",
            user_email="rj@example.com",
            user_password=generate_password_hash("rj123"),
            user_role="staff",
            user_status="approved"
        )
        db.session.add(staff9)
        db.session.commit()

    staff10 = User.query.filter_by(user_email="an@example.com").first()
    if not staff10:
        staff10 = User(
            user_name="Anjali Nair",
            user_email="an@example.com",
            user_password=generate_password_hash("an123"),
            user_role="staff",
            user_status="approved"
        )
        db.session.add(staff10)
        db.session.commit()


    # --- Sample Treks ---
  
    trek1 = Treck.query.filter_by(treck_name="Valley of Flowers").first()
    if not trek1:
        trek1 = Treck(
            treck_name="Valley of Flowers",
            treck_location="Uttarakhand",
            treck_difficulty="Moderate",
            treck_duration=5,
            treck_price=8000,
            assigned_staff_id=staff1.user_id,
            treck_status="Open",
            available_slots=10,
            start_date=datetime(2026, 9, 10),
            end_date=datetime(2026, 9, 15)
        )
        db.session.add(trek1)
        db.session.commit()

    trek2 = Treck.query.filter_by(treck_name="Hampta Pass").first()
    if not trek2:
        trek2 = Treck(
            treck_name="Hampta Pass",
            treck_location="Himachal Pradesh",
            treck_difficulty="Moderate",
            treck_duration=5,
            treck_price=7500,
            assigned_staff_id=staff2.user_id,
            treck_status="Open",
            available_slots=15,
            start_date=datetime(2026, 9, 12),
            end_date=datetime(2026, 9, 17)
        )
        db.session.add(trek2)
        db.session.commit()

    trek3 = Treck.query.filter_by(treck_name="Kedarkantha").first()
    if not trek3:
        trek3 = Treck(
            treck_name="Kedarkantha",
            treck_location="Uttarakhand",
            treck_difficulty="Moderate",
            treck_duration=6,
            treck_price=8500,
            assigned_staff_id=staff3.user_id,
            treck_status="Open",
            available_slots=12,
            start_date=datetime(2026, 12, 15),
            end_date=datetime(2026, 12, 21)
        )
        db.session.add(trek3)
        db.session.commit()

    trek4 = Treck.query.filter_by(treck_name="Triund Trek").first()
    if not trek4:
        trek4 = Treck(
            treck_name="Triund Trek",
            treck_location="Himachal Pradesh",
            treck_difficulty="Easy",
            treck_duration=2,
            treck_price=2000,
            assigned_staff_id=staff4.user_id,
            treck_status="Open",
            available_slots=20,
            start_date=datetime(2026, 10, 5),
            end_date=datetime(2026, 10, 7)
        )
        db.session.add(trek4)
        db.session.commit()

    trek5 = Treck.query.filter_by(treck_name="Roopkund Trek").first()
    if not trek5:
        trek5 = Treck(
            treck_name="Roopkund Trek",
            treck_location="Uttarakhand",
            treck_difficulty="Difficult",
            treck_duration=8,
            treck_price=12500,
            assigned_staff_id=staff5.user_id,
            treck_status="Open",
            available_slots=8,
            start_date=datetime(2026, 10, 10),
            end_date=datetime(2026, 10, 18)
        )
        db.session.add(trek5)
        db.session.commit()

    trek6 = Treck.query.filter_by(treck_name="Chadar Trek").first()
    if not trek6:
        trek6 = Treck(
            treck_name="Chadar Trek",
            treck_location="Ladakh",
            treck_difficulty="Difficult",
            treck_duration=9,
            treck_price=22000,
            assigned_staff_id=staff6.user_id,
            treck_status="Closed",
            available_slots=0,
            start_date=datetime(2027, 1, 15),
            end_date=datetime(2027, 1, 24)
        )
        db.session.add(trek6)
        db.session.commit()

    trek7 = Treck.query.filter_by(treck_name="Kheerganga").first()
    if not trek7:
        trek7 = Treck(
            treck_name="Kheerganga",
            treck_location="Himachal Pradesh",
            treck_difficulty="Easy",
            treck_duration=2,
            treck_price=2500,
            assigned_staff_id=staff7.user_id,
            treck_status="Open",
            available_slots=15,
            start_date=datetime(2026, 10, 20),
            end_date=datetime(2026, 10, 22)
        )
        db.session.add(trek7)
        db.session.commit()

    trek8 = Treck.query.filter_by(treck_name="Sandakphu Trek").first()
    if not trek8:
        trek8 = Treck(
            treck_name="Sandakphu Trek",
            treck_location="West Bengal",
            treck_difficulty="Moderate",
            treck_duration=7,
            treck_price=11000,
            assigned_staff_id=staff8.user_id,
            treck_status="Open",
            available_slots=10,
            start_date=datetime(2026, 11, 5),
            end_date=datetime(2026, 11, 12)
        )
        db.session.add(trek8)
        db.session.commit()

    trek9 = Treck.query.filter_by(treck_name="Kuari Pass").first()
    if not trek9:
        trek9 = Treck(
            treck_name="Kuari Pass",
            treck_location="Uttarakhand",
            treck_difficulty="Moderate",
            treck_duration=6,
            treck_price=9500,
            assigned_staff_id=staff9.user_id,
            treck_status="Open",
            available_slots=12,
            start_date=datetime(2026, 11, 15),
            end_date=datetime(2026, 11, 21)
        )
        db.session.add(trek9)
        db.session.commit()

    trek10 = Treck.query.filter_by(treck_name="Markha Valley").first()
    if not trek10:
        trek10 = Treck(
            treck_name="Markha Valley",
            treck_location="Ladakh",
            treck_difficulty="Difficult",
            treck_duration=8,
            treck_price=18000,
            assigned_staff_id=staff10.user_id,
            treck_status="Open",
            available_slots=8,
            start_date=datetime(2026, 8, 25),
            end_date=datetime(2026, 9, 2)
        )
        db.session.add(trek10)
        db.session.commit()


    # --- Sample Users ---

    user1 = User.query.filter_by(user_email="ravi@example.com").first()
    if not user1:
        user1 = User(
            user_name="Ravi Kumar",
            user_email="ravi@example.com",
            user_password=generate_password_hash("ravi123"),
            user_role="user",
            user_status="approved"
        )
        db.session.add(user1)
        db.session.commit()

    user2 = User.query.filter_by(user_email="sita@example.com").first()
    if not user2:
        user2 = User(
            user_name="Sita Ram",
            user_email="sita@example.com",
            user_password=generate_password_hash("sita123"),
            user_role="user",
            user_status="approved"
        )
        db.session.add(user2)
        db.session.commit()

    user3 = User.query.filter_by(user_email="karthik@example.com").first()
    if not user3:
        user3 = User(
            user_name="Karthik M",
            user_email="karthik@example.com",
            user_password=generate_password_hash("karthik123"),
            user_role="user",
            user_status="approved"
        )
        db.session.add(user3)
        db.session.commit()

    user4 = User.query.filter_by(user_email="pooja@example.com").first()
    if not user4:
        user4 = User(
            user_name="Pooja Sharma",
            user_email="pooja@example.com",
            user_password=generate_password_hash("pooja123"),
            user_role="user",
            user_status="approved"
        )
        db.session.add(user4)
        db.session.commit()

    user5 = User.query.filter_by(user_email="arun@example.com").first()
    if not user5:
        user5 = User(
            user_name="Arun Patel",
            user_email="arun@example.com",
            user_password=generate_password_hash("arun123"),
            user_role="user",
            user_status="approved"
        )
        db.session.add(user5)
        db.session.commit()

    print("Seed data added successfully.")
