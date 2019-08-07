"""
This is the main application from which to run EDA Miner. Use a command \
like `gunicorn wsgi:application`. It is also here where you can add new apps.

Notes to others:
    * The login manager is defined here because otherwise it caused a \
    circular dependency error.
    * To add a new app follow the instructions below (steps 0 - 4). If the \
    app doesn't need login then skip steps 1-3. Also skip the 0th step if \
    it is not a Dash app.
"""

from flask_app import flask_app
from config import db_config
from models import User
from data_server import app as data_app
from viz_server import app as viz_app
from model_server import app as model_app
from docs_server import app as docs_app
from users_mgt import db

from werkzeug.wsgi import DispatcherMiddleware
from flask import current_app, redirect
from flask_login import LoginManager
import dash_core_components as dcc
from templates import base_dash


# Handle generic configurations, DO NOT MODIFY unless you
# want to change server stuffs.

# Initialize the login manager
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


# If you're adding a new app, follow the steps below here

# STEP 0
# Dash applications initial html can be modified by using
# index strings. This one is responsible for the menus.
# Flask apps don't need this (nor can they use it).
data_app.index_string = base_dash.dash_appstring
viz_app.index_string = base_dash.dash_appstring
model_app.index_string = base_dash.dash_appstring
docs_app.index_string = base_dash.dash_appstring

# STEP 1
# Initialize the login manager
# Initialize the login manager for each of the apps
login_manager.init_app(flask_app)
# For the Dash apps, initialize the underlying Flask server
login_manager.init_app(data_app.server)
login_manager.init_app(viz_app.server)
login_manager.init_app(model_app.server)


# STEP 2
# Configure your apps' database & session configurations
flask_app.config.update(**db_config)
data_app.server.config.update(**db_config)
viz_app.server.config.update(**db_config)
model_app.server.config.update(**db_config)


# STEP 3
# Connect the apps to the database
db.init_app(flask_app)
db.init_app(data_app.server)
db.init_app(viz_app.server)
db.init_app(model_app.server)


# STEP 4
# Give them a sub-domain to use
application = DispatcherMiddleware(flask_app, {
    "/data": data_app.server,
    "/viz": viz_app.server,
    "/modeling": model_app.server,
    "/docs": docs_app.server
})
