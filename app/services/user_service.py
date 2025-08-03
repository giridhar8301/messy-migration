from app.models.user import User
from app.config.db import db
from sqlalchemy.exc import SQLAlchemyError
from app.utils.security import hash_password, check_password

# Create a new user
def create_new_user(data):
    try:
        hashed_pw = hash_password(data["password"])
        user = User(name=data["name"], email=data["email"], password=hashed_pw)
        db.session.add(user)
        db.session.commit()
        return user, None
    except SQLAlchemyError as e:
        db.session.rollback()
        return None, str(e)

# Get user by ID
def get_user_by_id(user_id):
    return User.query.get(user_id)

# Update user info
def update_existing_user(user, data):
    try:
        user.name = data.get("name", user.name)
        user.email = data.get("email", user.email)
        db.session.commit()
        return user, None
    except SQLAlchemyError as e:
        db.session.rollback()
        return None, str(e)

# Delete user
def delete_user_by_id(user):
    try:
        db.session.delete(user)
        db.session.commit()
        return True, None
    except SQLAlchemyError as e:
        db.session.rollback()
        return False, str(e)

# Get all users
def get_all_users():
    return User.query.all()

# Search users by name
def search_users_by_name(name):
    return User.query.filter(User.name.like(f"%{name}%")).all()

# Login user (check hashed password)
def login_user(email, password):
    user = User.query.filter_by(email=email).first()
    if user and check_password(password, user.password):
        return user
    return None
