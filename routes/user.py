from flask import Blueprint, render_template, redirect, url_for, session, flash, request
from models import db, User, Treck, Booking
from datetime import datetime

user_bp = Blueprint('user', __name__)


def require_user():
    """Returns True if session belongs to a logged-in user, else flashes+redirects."""
    return 'user_id' in session and session.get('user_role') == 'user'


@user_bp.route('/user_dashboard')
def user_dashboard():
    if not require_user():
        flash("Access denied. Users only.", "danger")
        return redirect(url_for("auth.login"))

    search = request.args.get('search', '').strip()
    difficulty = request.args.get('difficulty', '')

    query = Treck.query.filter_by(treck_status='Open')
    if search:
        query = query.filter(Treck.treck_location.ilike(f'%{search}%'))
    if difficulty:
        query = query.filter_by(treck_difficulty=difficulty)

    treks = query.order_by(Treck.start_date.desc()).all()

    recent_bookings = Booking.query.filter_by(
        user_id=session.get('user_id'), book_status='Booked'
    ).order_by(Booking.book_date.desc()).limit(3).all()

    return render_template('user/user_dashboard.html', treks=treks, recent_bookings=recent_bookings)


@user_bp.route('/treck_details/<int:treck_id>')
def treck_details(treck_id):
    if not require_user():
        flash("Access denied. Users only.", "danger")
        return redirect(url_for("auth.login"))

    treck = Treck.query.get(treck_id)
    if not treck:
        flash("Treck not found.", "danger")
        return redirect(url_for('user.user_dashboard'))

    already_booked = Booking.query.filter_by(
        user_id=session.get('user_id'), treck_id=treck_id, book_status='Booked'
    ).first() is not None

    return render_template('user/user_treck_details.html', treck=treck, already_booked=already_booked)


@user_bp.route('/book_treck/<int:treck_id>', methods=['POST'])
def book_treck(treck_id):
    if not require_user():
        flash("Access denied. Users only.", "danger")
        return redirect(url_for("auth.login"))

    user_id = session.get('user_id')
    treck = Treck.query.get(treck_id)

    if not treck:
        flash("Treck not found.", "danger")
        return redirect(url_for('user.user_dashboard'))

    if treck.treck_status != 'Open':
        flash("This treck is not open for booking.", "danger")
        return redirect(url_for('user.user_dashboard'))

    if not treck.available_slots or treck.available_slots <= 0:
        flash("No available slots for this treck.", "danger")
        return redirect(url_for('user.user_dashboard'))

    existing = Booking.query.filter_by(
        user_id=user_id, treck_id=treck_id, book_status='Booked'
    ).first()
    if existing:
        flash("You've already booked this treck.", "warning")
        return redirect(url_for('user.user_dashboard'))

    new_booking = Booking(user_id=user_id, treck_id=treck_id, book_date=datetime.now())
    db.session.add(new_booking)
    treck.available_slots -= 1
    db.session.commit()

    flash("Treck booked successfully!", "success")
    return redirect(url_for('user.user_dashboard'))


@user_bp.route('/user_mybookings')
def user_mybookings():
    if not require_user():
        flash("Access denied. Users only.", "danger")
        return redirect(url_for("auth.login"))

    user_id = session.get('user_id')
    bookings = Booking.query.filter_by(
        user_id=user_id, book_status='Booked'
    ).order_by(Booking.book_date.desc()).all()

    return render_template('user/user_mybookings.html', bookings=bookings)


@user_bp.route('/cancel_booking/<int:booking_id>', methods=['POST'])
def cancel_booking(booking_id):
    if not require_user():
        flash("Access denied. Users only.", "danger")
        return redirect(url_for("auth.login"))

    booking = Booking.query.get(booking_id)

    if not booking or booking.user_id != session.get('user_id'):
        flash("Booking not found.", "danger")
        return redirect(url_for('user.user_mybookings'))

    booking.book_status = 'Cancelled'
    booking.treck.available_slots += 1
    db.session.commit()

    flash("Booking cancelled.", "success")
    return redirect(url_for('user.user_mybookings'))


@user_bp.route('/user_trek_history')
def user_trek_history():
    if not require_user():
        flash("Access denied. Users only.", "danger")
        return redirect(url_for("auth.login"))

    user_id = session.get('user_id')
    history = Booking.query.filter_by(user_id=user_id).filter(
        Booking.book_status.in_(['Completed', 'Cancelled'])
    ).order_by(Booking.book_date.desc()).all()

    return render_template('user/user_treck_history.html', history=history)


@user_bp.route('/user_profile', methods=['GET', 'POST'])
def user_profile():
    if not require_user():
        flash("Access denied. Users only.", "danger")
        return redirect(url_for("auth.login"))

    user = User.query.get(session.get('user_id'))

    if request.method == 'POST':
        user.user_email = request.form.get('email', user.user_email)
        db.session.commit()
        flash("Profile updated.", "success")
        return redirect(url_for('user.user_profile'))

    return render_template('user/user_profile.html', user=user)