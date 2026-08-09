from flask import *
from werkzeug.security import generate_password_hash, check_password_hash
from models import db, User


auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/login',methods=['GET', 'POST'])
def login():
    if request.method=='POST':
        email = request.form["email"].strip()
        pwd = request.form["password"]
        user = User.query.filter_by(user_email=email).first()
        if user and check_password_hash(user.user_password, pwd):
            # Check blacklist BEFORE deciding which dashboard to show
            if user.user_status == "blacklisted":
                flash("Your account has been blacklisted. Contact admin.", "danger")
                return redirect(url_for("auth.login"))

            # Staff must be approved by admin before they can log in
            if user.user_role == "staff" and user.user_status != "approved":
                flash("Your staff account is awaiting admin approval.", "warning")
                return redirect(url_for("auth.login"))

            # Only NOW do we let them in — save who's logged in
            session['user_id'] = user.user_id
            session['user_role'] = user.user_role

            if user.user_role == "admin":
                return redirect(url_for('admin.admin_dashboard'))
            if user.user_role == "staff":
                return redirect(url_for('staff.staff_dashboard'))
            return redirect(url_for('user.user_dashboard'))
        else:
            flash("Invalid email or password.", "danger")
            return redirect(url_for("auth.login"))
    return render_template('auth/login_page.html')

@auth_bp.route('/register',methods=['GET', 'POST'])
def register():
    if request.method == "POST":
        u_name = request.form["user_name"].strip()
        email = request.form["email"].strip()
        pwd = request.form["password"]
        confirm_pwd=request.form["confirm_password"]
        role=request.form["role"]
        if role not in ["staff", "user"]:
            flash("Invalid role selected.", "danger")
            return redirect(url_for("auth.register"))
        if pwd != confirm_pwd :
            flash("pwd didnt match. Re-enter")
            return redirect(url_for("auth.register"))
        if not u_name or not email or not pwd or not confirm_pwd:
            flash("All required fields must be filled.", "danger")
            return redirect(url_for("auth.register"))
        if len(pwd) < 6:
            flash("Password must be at least 6 characters long.", "danger")
            return redirect(url_for("auth.register"))
        if User.query.filter_by(user_name=u_name).first():
            flash("Username already taken.", "danger")
            return redirect(url_for("auth.register"))
        if User.query.filter_by(user_email=email).first():
            flash("Email already registered.", "danger")
            return redirect(url_for("auth.register"))
        
        # Staff needs admin approval before they can log in. Users don't.
        if role == "staff":
            initial_status = "pending"
        else:
            initial_status = "approved"
        hashed_pwd = generate_password_hash(pwd)
        new_user = User(
            user_name=u_name,
            user_email=email,
            user_password=hashed_pwd,
            user_role=role,
            user_status=initial_status   # <-- was hardcoded "pending" before, now depends on role
        )
        db.session.add(new_user)
        db.session.commit()
        flash("Registration successful! Please log in.", "success")
        return redirect(url_for("auth.login"))
    return render_template('auth/register_page.html')

@auth_bp.route('/logout')
def logout():
    # Clears out the user_id and role from the browser session
    session.clear()
    flash('You have been logged out.', 'info')
    return redirect(url_for('home'))