# intializations
from flask import *
from werkzeug.security import generate_password_hash

# importing blueprint #
from routes.auth import auth_bp


from models import db, User

app=Flask(__name__)

# configurations
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///trekking.db'
app.config['SECRET_KEY'] = 'trecking_managment_secret_key'

db.init_app(app)

# admin data setup
with app.app_context():
    db.create_all()
    if not User.query.filter_by(user_role="admin").first():
        hashed_password=generate_password_hash('admin123')
        admin = User(
            user_id= 1,
            user_name="admin",
            user_email="admin@trekking.com",
            user_password=hashed_password,
            user_role="admin",
            user_status='admin'
        )
        db.session.add(admin)
        db.session.commit()
        print("admin created successfuuly..")
    else:
        print("admin not created successfully..")

@app.route('/main')
def home():
    return "Home page opened successfully"

app.register_blueprint(auth_bp)


if __name__=='__main__' :
    app.run(debug=True)
