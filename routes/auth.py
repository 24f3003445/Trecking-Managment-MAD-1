from flask import *
from werkzeug.security import  check_password_hash
from models import db, User

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/login',methods=['GET', 'POST'])
def login():
    if request.method=='POST':
        email = request.form["email"].strip()
        pwd = request.form["password"]
        user = User.query.filter_by(user_email=email).first()
        if user and check_password_hash(user.password, pwd):
            if user.status=="blacklisted" :
                flash("Your account has been blacklisted. Contact admin.", "danger")
                return redirect(url_for("auth.login"))
            if user.role=="admin" :
                return render_template('admin/admin_dashboard.html')
            if user.role=="staff":
                return render_template('staff/staff_dashboard.html')
            return render_template('user/user_dashboard.html')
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
        if pwd != confirm_pwd :
            flash("pwd didnt match. Re-enter")
            return redirect(url_for("auth.register"))
        if not u_name or not email or not pwd or not confirm_pwd:
            flash("All required fields must be filled.", "danger")
            return redirect(url_for("auth.register"))
        if len(pwd) < 6:
            flash("Password must be at least 6 characters long.", "danger")
            return redirect(url_for("auth.register"))
        if User.query.filter_by(username=u_name).first():
            flash("Username already taken.", "danger")
            return redirect(url_for("auth.register"))
        if User.query.filter_by(email=email).first():
            flash("Email already registered.", "danger")
            return redirect(url_for("auth.register"))
        new_user=User(
            user_name=u_name,
            user_email=email,
            user_password=confirm_pwd,
            user_role=role,
            user_status="pending"
        )
        db.session.add(new_user)
        db.session.commit()
        flash("Registration successful! Please log in.", "success")
        return redirect(url_for("auth.login"))
    return render_template('auth/register_page.html')
