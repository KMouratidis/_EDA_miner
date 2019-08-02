"""
This module is only here because of the Dash app spanning multiple files. \
General configurations of the underlying app and server go here as well.

Global Variables:
    - server: The underlying Flask server, probably needed only for \
              deployment.
    - app: The Dash server, imported everywhere that a dash callback \
           needs to be defined.

Notes to others:
    DO NOT MODIFY WITHOUT PERMISSION! These settings should rarely be \
    tampered with, if at all.
"""

from dash import Dash

################## Private start ##################
from config import config
from users_mgt import db, User as base

import os
from flask_login import LoginManager, UserMixin
################## Private end ##################

DEBUG = True
external_stylesheets = ["https://use.fontawesome.com/releases/v5.8.1/css/all.css",
                        "https://stackpath.bootstrapcdn.com/bootstrap/4.3.1/css/bootstrap.min.css"]

app = Dash(__name__, external_stylesheets=external_stylesheets,
           requests_pathname_prefix="/dash/")

# app.scripts.config.serve_locally = True
# app.css.config.serve_locally = True

# Only to be used in production, safely ignore for now
server = app.server

# Any other configurations for the Dash/Flask server go here
app.config['suppress_callback_exceptions'] = True
# app.config["TEMPLATES_AUTO_RELOAD"] = True
# app.config['SEND_FILE_MAX_AGE_DEFAULT'] = 0

# This is what the rendered html will look like
app.index_string = '''
<!DOCTYPE html>
<html>
    <head>

    <!-- Global site tag (gtag.js) - Google Analytics -->
    <script async src="https://www.googletagmanager.com/gtag/js?id=UA-143785705-1"></script>
    <script>
      window.dataLayer = window.dataLayer || [];
      function gtag(){dataLayer.push(arguments);}
      gtag('js', new Date());

      gtag('config', 'UA-143785705-1');
    </script>


        <script src="https://code.jquery.com/jquery-3.3.1.slim.min.js" integrity="sha384-q8i/X+965DzO0rT7abK41JStQIAqVgRVzpbzo5smXKp4YfRvH+8abtTE1Pi6jizo" crossorigin="anonymous"></script>
        <script src="https://cdnjs.cloudflare.com/ajax/libs/popper.js/1.14.7/umd/popper.min.js" integrity="sha384-UO2eT0CpHqdSJQ6hJty5KVphtPhzWj9WO1clHTMGa3JDZwrnQq4sF86dIHNDz0W1" crossorigin="anonymous"></script>
        <script src="https://stackpath.bootstrapcdn.com/bootstrap/4.3.1/js/bootstrap.min.js" integrity="sha384-JjSmVgyd0p3pXB1rRibZUAYoIIy6OrQ6VrjIEaFf/nJGzIxFDsf4x0xIM+B07jRM" crossorigin="anonymous"></script>
        <script src="https://cdn.jsdelivr.net/npm/react-dom@15.4.2/dist/react-dom.min.js"></script>
        {%metas%}
        <title>EDA Miner</title>
        {%favicon%}
        {%css%}
    </head>
    <body>
        <div class="app0">{%app_entry%}</div>

        <footer>
            {%config%}
            {%scripts%}
            {%renderer%}
        </footer>
    </body>
</html>
'''

################## Private start ##################
# With love to https://github.com/RafaelMiquelino/dash-flask-login

server.config.update(
    SECRET_KEY=os.urandom(12),
    SQLALCHEMY_DATABASE_URI=config.get('database', 'con'),
    SQLALCHEMY_TRACK_MODIFICATIONS=False
)

db.init_app(server)

# Setup the LoginManager for the server
login_manager = LoginManager()
login_manager.init_app(server)
login_manager.login_view = '/login'


# Create User class with UserMixin
class User(UserMixin, base):
    pass


# callback to reload the user object
@login_manager.user_loader
def load_user(user_id):
    """
    When the user logs in, reload.

    Args:
        user_id (str or int): ID of the user.

    Returns:
        object: The user object.

    TODO:
        Investigate internals and modify appropriately.
    """

    return User.query.get(int(user_id))
################## Private end ##################
