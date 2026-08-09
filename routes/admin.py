from flask import *
from models import db, User, Treck, Booking
from datetime import datetime

admin_bp = Blueprint('admin', __name__)


def require_admin():
    return 'user_id' in session and session.get('user_role') == 'admin'


@admin_bp.route('/admin_dashboard')
def admin_dashboard():
    if not require_admin():
        flash("Access denied. Admins only.", "danger")
        return redirect(url_for("auth.login"))

    total_no_of_trecks = Treck.query.count()
    total_no_of_users = User.query.filter_by(user_role="user").count()
    total_no_of_staff = User.query.filter_by(user_role="staff").count()
    total_no_of_bookings = Booking.query.count()
    recent_bookings = Booking.query.order_by(Booking.book_date.desc()).limit(2).all()
    return render_template('admin/admin_dashboard.html', total_trecks=total_no_of_trecks, total_users=total_no_of_users, total_staff=total_no_of_staff, total_bookings=total_no_of_bookings, recent_bookings=recent_bookings)


@admin_bp.route('/bookings')
def admin_bookings():
    if not require_admin():
        flash("Access denied. Admins only.", "danger")
        return redirect(url_for("auth.login"))

    search = request.args.get('search', '').strip()

    all_bookings = Booking.query.order_by(Booking.book_date.desc()).all()

    if search:
        search_lower = search.lower()
        all_bookings = [
            b for b in all_bookings
            if search_lower in b.user.user_name.lower()
            or search_lower in b.treck.treck_name.lower()
            or search == str(b.book_id)
        ]

    return render_template('admin/admin_bookings.html', all_bookings=all_bookings, search=search)


# Manage Treks
@admin_bp.route('/trecks')
def admin_treks():
    if not require_admin():
        flash("Access denied. Admins only.", "danger")
        return redirect(url_for("auth.login"))

    search = request.args.get('search', '').strip()

    query = Treck.query
    if search:
        if search.isdigit():
            query = query.filter(Treck.treck_id == int(search))
        else:
            query = query.filter(Treck.treck_name.ilike(f'%{search}%'))

    all_Trek = query.order_by(Treck.treck_id.asc()).all()
    approved_staff = User.query.filter_by(user_role='staff', user_status='approved').all()
    return render_template('admin/admin_manage_treks.html', all_Trek=all_Trek, approved_staff=approved_staff, search=search)


@admin_bp.route('/trecks/add', methods=['POST'])
def add_treck():
    if not require_admin():
        flash("Access denied. Admins only.", "danger")
        return redirect(url_for("auth.login"))

    treck_name = request.form['treck_name']
    treck_location = request.form['treck_location']
    treck_difficulty = request.form['treck_difficulty']
    treck_duration = int(request.form['treck_duration'])
    treck_price = int(request.form['treck_price'])
    assigned_staff_id = int(request.form['assigned_staff_id'])
    available_slots = int(request.form['available_slots'])
    start_date = datetime.strptime(request.form['start_date'], '%Y-%m-%d')
    end_date = datetime.strptime(request.form['end_date'], '%Y-%m-%d')

    new_treck = Treck(
        treck_name=treck_name,
        treck_location=treck_location,
        treck_difficulty=treck_difficulty,
        treck_duration=treck_duration,
        treck_price=treck_price,
        assigned_staff_id=assigned_staff_id,
        treck_status='Open',
        available_slots=available_slots,
        start_date=start_date,
        end_date=end_date
    )

    db.session.add(new_treck)
    db.session.commit()
    flash("Treck added successfully!", "success")
    return redirect(url_for('admin.admin_treks'))


@admin_bp.route('/trecks/edit/<int:treck_id>', methods=['GET', 'POST'])
def edit_treck(treck_id):
    if not require_admin():
        flash("Access denied. Admins only.", "danger")
        return redirect(url_for("auth.login"))

    treck = Treck.query.get(treck_id)
    if not treck:
        flash("Treck not found.", "danger")
        return redirect(url_for('admin.admin_treks'))

    if request.method == 'POST':
        treck.treck_name = request.form['treck_name']
        treck.treck_location = request.form['treck_location']
        treck.treck_difficulty = request.form['treck_difficulty']
        treck.treck_duration = int(request.form['treck_duration'])
        treck.treck_price = int(request.form['treck_price'])
        treck.assigned_staff_id = int(request.form['assigned_staff_id'])
        treck.available_slots = int(request.form['available_slots'])
        treck.start_date = datetime.strptime(request.form['start_date'], '%Y-%m-%d')
        treck.end_date = datetime.strptime(request.form['end_date'], '%Y-%m-%d')

        db.session.commit()
        flash("Treck updated successfully!", "success")
        return redirect(url_for('admin.admin_treks'))

    approved_staff = User.query.filter_by(user_role='staff', user_status='approved').all()
    return render_template('admin/admin_edit_treck.html', new_Treck=treck, approved_staff=approved_staff)


@admin_bp.route('/trecks/delete/<int:treck_id>', methods=['POST'])
def delete_treck(treck_id):
    if not require_admin():
        flash("Access denied. Admins only.", "danger")
        return redirect(url_for("auth.login"))

    treck = Treck.query.get(treck_id)
    if treck:
        db.session.delete(treck)
        db.session.commit()
        flash("Treck deleted successfully!", "success")
    else:
        flash("Treck not found.", "danger")

    return redirect(url_for('admin.admin_treks'))


# Manage Staff
@admin_bp.route('/admin/manage_staff')
def manage_staff():
    if not require_admin():
        flash("Access denied. Admins only.", "danger")
        return redirect(url_for("auth.login"))

    search = request.args.get('search', '').strip()

    base_query = User.query.filter_by(user_role='staff')
    if search:
        if search.isdigit():
            base_query = base_query.filter(User.user_id == int(search))
        else:
            base_query = base_query.filter(User.user_name.ilike(f'%{search}%'))

    all_staff = base_query.all()
    pending_staff = [s for s in all_staff if s.user_status == 'pending']
    approved_staff = [s for s in all_staff if s.user_status == 'approved']
    blacklisted_staff = [s for s in all_staff if s.user_status == 'blacklisted']

    return render_template('admin/admin_manage_staff.html', all_staff=all_staff, pending_staff=pending_staff, approved_staff=approved_staff, blacklisted_staff=blacklisted_staff, search=search)


@admin_bp.route('/staff/approve/<int:staff_id>', methods=['POST'])
def approve_staff(staff_id):
    if not require_admin():
        flash("Access denied. Admins only.", "danger")
        return redirect(url_for("auth.login"))

    staff_member = User.query.get(staff_id)

    if staff_member and staff_member.user_role == 'staff':
        staff_member.user_status = 'approved'
        db.session.commit()
        flash(f"Staff account for {staff_member.user_name} has been approved.", "success")
    else:
        flash("Error: Staff member not found.", "danger")

    return redirect(url_for('admin.manage_staff'))


@admin_bp.route('/staff/reject/<int:staff_id>', methods=['POST'])
def reject_staff(staff_id):
    if not require_admin():
        flash("Access denied. Admins only.", "danger")
        return redirect(url_for("auth.login"))

    staff_member = User.query.get(staff_id)

    if staff_member and staff_member.user_role == 'staff':
        staff_member.user_status = 'blacklisted'
        db.session.commit()
        flash(f"Staff account for {staff_member.user_name} has been blacklisted.", "success")
    else:
        flash("Error: Staff member not found.", "danger")

    return redirect(url_for('admin.manage_staff'))


@admin_bp.route('/staff/blacklist/<int:staff_id>', methods=['POST'])
def blacklist_staff(staff_id):
    if not require_admin():
        flash("Access denied. Admins only.", "danger")
        return redirect(url_for("auth.login"))

    staff_member = User.query.get(staff_id)

    if staff_member and staff_member.user_role == 'staff':
        staff_member.user_status = 'blacklisted'
        db.session.commit()
        flash(f"Staff account for {staff_member.user_name} has been blacklisted.", "success")
    else:
        flash("Error: Staff member not found.", "danger")

    return redirect(url_for('admin.manage_staff'))


# Manage Users
@admin_bp.route('/users')
def manage_users():
    if not require_admin():
        flash("Access denied. Admins only.", "danger")
        return redirect(url_for("auth.login"))

    search = request.args.get('search', '').strip()

    query = User.query.filter_by(user_role='user')
    if search:
        if search.isdigit():
            query = query.filter(User.user_id == int(search))
        else:
            query = query.filter(User.user_name.ilike(f'%{search}%'))

    all_users = query.all()
    return render_template('admin/admin_manage_users.html', all_users=all_users, search=search)


@admin_bp.route('/users/blacklist/<int:user_id>', methods=['POST'])
def blacklist_user(user_id):
    if not require_admin():
        flash("Access denied. Admins only.", "danger")
        return redirect(url_for("auth.login"))

    user = User.query.get(user_id)

    if user and user.user_role == 'user':
        user.user_status = 'blacklisted'
        db.session.commit()
        flash(f"User account for {user.user_name} has been blacklisted.", "success")
    else:
        flash("Error: User not found.", "danger")

    return redirect(url_for('admin.manage_users'))