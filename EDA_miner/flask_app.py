from flask import Flask, redirect, current_app
from flask_login import login_user, LoginManager, UserMixin, logout_user
from flask_login import login_required
from werkzeug.security import check_password_hash
from users_mgt import db, User as base
from config import config
import os

from data_server import app as data_app
from viz_server import app as viz_app
from model_server import app as model_app


SECRET_KEY = os.urandom(12)

flask_app = Flask(__name__)

flask_app.config["TEMPLATES_AUTO_RELOAD"] = True
flask_app.config['SEND_FILE_MAX_AGE_DEFAULT'] = 0

# Load configurations for the database
flask_app.config.update(
    SECRET_KEY=SECRET_KEY,
    SQLALCHEMY_DATABASE_URI=config.get('database', 'con'),
    SQLALCHEMY_TRACK_MODIFICATIONS=False
)

# Initialize database extension
db.init_app(flask_app)


# Overwrites / extends the User class which represents
# the DB model so that it can be used with the login manager
class User(UserMixin, base):
    pass


login_manager = LoginManager()

login_manager.init_app(flask_app)
login_manager.login_view = '/login'

login_manager.init_app(data_app.server)
login_manager.init_app(viz_app.server)
login_manager.init_app(model_app.server)


# callback to reload the user object
@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


data_app.server.config.update(
    SECRET_KEY=SECRET_KEY,
    SQLALCHEMY_DATABASE_URI=config.get('database', 'con'),
    SQLALCHEMY_TRACK_MODIFICATIONS=False
)

viz_app.server.config.update(
    SECRET_KEY=SECRET_KEY,
    SQLALCHEMY_DATABASE_URI=config.get('database', 'con'),
    SQLALCHEMY_TRACK_MODIFICATIONS=False
)

model_app.server.config.update(
    SECRET_KEY=SECRET_KEY,
    SQLALCHEMY_DATABASE_URI=config.get('database', 'con'),
    SQLALCHEMY_TRACK_MODIFICATIONS=False
)

# Connect the apps to the database
db.init_app(data_app.server)
db.init_app(viz_app.server)
db.init_app(model_app.server)


@flask_app.route("/")
def index():
    return """
        Hello!
        <a href="/login">Login first!</a>
    """


@flask_app.route("/login/")
def login():

    user = User.query.filter_by(username="admin").first()
    if user:
        if check_password_hash(user.password, "admin"):
            login_user(user)

            return """
                Hello! You're logged-in.
                <a href="/data">Data app</a>
                <a href="/viz">Viz app</a>
                <a href="/modeling">Model app</a>
            """

    return "SOMETHING WENT WRONG"


@flask_app.route("/logout/")
def logout():

    user = User.query.filter_by(username="admin").first()
    if user:
        logout_user()

        return """
            Hello! You're logged-out.
            <a href="/data">Data app</a>
            <a href="/viz">Viz app</a>
            <a href="/modeling">Model app</a>
        """

    return "SOMETHING WENT WRONG"


# The user tries to access a view they are not authorized for. NUKE EM!!
@login_manager.unauthorized_handler
def unauthorized():
    message = """LOG-IN FIRST, NOOB. YOU SUCK!"""

    if current_app.name.startswith("flask"):
        return f"<h2>{message}<h2>"

    else:
        # if it is a dash app, you can write Dash here
        import dash_core_components as dcc
        return dcc.Location(id="go_login", pathname="/login")


@flask_app.route("/secret_page/")
@login_required
def secret_page():
    return "We are good"
