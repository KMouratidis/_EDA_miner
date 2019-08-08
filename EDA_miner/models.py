"""
This module is responsible for creating the database storing the users, \
and defining actions for user management. Take the database and login \
manager extensions from `app_extensions` and use them here. Finally, import \
the user
"""

import dash_core_components as dcc
from sqlalchemy.sql import select
from werkzeug.security import generate_password_hash
from config import engine
from flask import current_app, redirect
from flask_login import UserMixin
from flask_login import LoginManager
from flask_sqlalchemy import SQLAlchemy


# Initialize the database extension
db = SQLAlchemy()


class User(db.Model, UserMixin):
    """
    ORM class for the user.
    """

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(15), unique=True)
    password = db.Column(db.String(255))
    email = db.Column(db.String(255), unique=True)


# Initialize the login manager extension
login_manager = LoginManager()
login_manager.login_view = '/login'


@login_manager.user_loader
def load_user(user_id):
    """
    Callback to reload the user object (from the docs)
    """
    return User.query.get(int(user_id))


@login_manager.unauthorized_handler
def unauthorized():
    """
    The user tries to access a view they are not authorized for. NUKE EM!!

    Returns:
        html or dash elements, essentially a 401
    """

    if current_app.name.startswith("flask"):
        # TODO: Return a 401 or something
        return redirect("/login")

    else:
        # If it is a dash app, you can write Dash here.
        # This one "redirects" (sets the url)
        return dcc.Location(id="go_login", pathname="/login")
