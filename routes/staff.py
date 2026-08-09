from flask import Blueprint, render_template, redirect, url_for, session, flash, request
from models import db, User, Treck, Booking

staff_bp = Blueprint('staff', __name__)


def require_staff():
    return 'user_id' in session and session.get('user_role') == 'staff'


@staff_bp.route('/staff_dashboard')
def staff_dashboard():
    if not require_staff():
        flash("Access denied. Staff only.", "danger")
        return redirect(url_for('auth.login'))

    staff_id = session.get('user_id')
    assigned_treks = Treck.query.filter_by(assigned_staff_id=staff_id).order_by(Treck.start_date.desc()).all()

    total_participants = 0
    for t in assigned_treks:
        total_participants += Booking.query.filter_by(treck_id=t.treck_id, book_status='Booked').count()

    open_treks_count = sum(1 for t in assigned_treks if t.treck_status == 'Open')

    return render_template(
        'staff/staff_dashboard.html',
        assigned_treks=assigned_treks,
        total_participants=total_participants,
        open_treks_count=open_treks_count
    )


@staff_bp.route('/staff_my_treks')
def staff_my_treks():
    if not require_staff():
        flash("Access denied. Staff only.", "danger")
        return redirect(url_for('auth.login'))

    staff_id = session.get('user_id')
    assigned_treks = Treck.query.filter_by(assigned_staff_id=staff_id).order_by(Treck.start_date.desc()).all()

    return render_template('staff/staff_my_treks.html', assigned_treks=assigned_treks)


@staff_bp.route('/staff_manage_trek/<int:treck_id>', methods=['GET', 'POST'])
def staff_manage_trek(treck_id):
    if not require_staff():
        flash("Access denied. Staff only.", "danger")
        return redirect(url_for('auth.login'))

    treck = Treck.query.get(treck_id)
    if not treck:
        flash("Treck not found.", "danger")
        return redirect(url_for('staff.staff_my_treks'))

    # Enforce "only assigned staff can manage their treks" from the spec
    if treck.assigned_staff_id != session.get('user_id'):
        flash("You are not authorized to manage this treck.", "danger")
        return redirect(url_for('staff.staff_my_treks'))

    if request.method == 'POST':
        new_slots = request.form.get('available_slots')
        new_status = request.form.get('treck_status')

        if new_slots not in (None, ''):
            try:
                treck.available_slots = int(new_slots)
            except ValueError:
                flash("Available slots must be a whole number.", "danger")
                return redirect(url_for('staff.staff_manage_trek', treck_id=treck_id))

        # Staff can only move a treck between these three statuses.
        # Pending/Approved are admin-level and set before staff ever sees it.
        if new_status in ['Open', 'Closed', 'Completed']:
            treck.treck_status = new_status
            if new_status == 'Completed':
                # Cascade: anyone still 'Booked' on a completed treck becomes 'Completed' too,
                # so it correctly shows up in the user's trek history.
                Booking.query.filter_by(treck_id=treck_id, book_status='Booked') \
                    .update({'book_status': 'Completed'})

        db.session.commit()
        flash("Treck updated successfully.", "success")
        return redirect(url_for('staff.staff_manage_trek', treck_id=treck_id))

    participants = Booking.query.filter_by(treck_id=treck_id, book_status='Booked').all()

    return render_template('staff/staff_manage_trek.html', treck=treck, participants=participants)


@staff_bp.route('/staff_participants')
def staff_participants():
    if not require_staff():
        flash("Access denied. Staff only.", "danger")
        return redirect(url_for('auth.login'))

    staff_id = session.get('user_id')
    treck_ids = [t.treck_id for t in Treck.query.filter_by(assigned_staff_id=staff_id).all()]

    participants = Booking.query.filter(
        Booking.treck_id.in_(treck_ids), Booking.book_status == 'Booked'
    ).order_by(Booking.book_date.desc()).all()

    return render_template('staff/staff_participants.html', participants=participants)


@staff_bp.route('/staff_profile', methods=['GET', 'POST'])
def staff_profile():
    if not require_staff():
        flash("Access denied. Staff only.", "danger")
        return redirect(url_for('auth.login'))

    staff = User.query.get(session.get('user_id'))

    if request.method == 'POST':
        staff.user_email = request.form.get('email', staff.user_email)
        db.session.commit()
        flash("Profile updated.", "success")
        return redirect(url_for('staff.staff_profile'))

    return render_template('staff/staff_profile.html', staff=staff)