"""
This module is for loading and creating application-wide configurations.
"""

import os
from sqlalchemy import create_engine
import env

CURRENT_DIR = os.path.dirname(__file__)

# Create a connection to the database
engine = create_engine(os.environ.get("DATABASE_URI", env.DATABASE_URI))

# Secret key for user sessions
# https://stackoverflow.com/a/42579388/6655150
SECRET_KEY = os.urandom(16)

config = {
    # Database & session configuration for the apps
    "SECRET_KEY": SECRET_KEY,
    "SQLALCHEMY_DATABASE_URI": os.environ.get("DATABASE_URI", env.DATABASE_URI),
    "SQLALCHEMY_TRACK_MODIFICATIONS": False,

    # Mail server configuration
    "MAIL_SERVER": "smtp.live.com",
    "MAIL_PORT": 587,
    "MAIL_USE_TLS": True,
    "MAIL_USERNAME": os.environ.get("MAIL_USERNAME", env.MAIL_USERNAME),
    "MAIL_PASSWORD": os.environ.get("MAIL_PASSWORD", env.MAIL_PASSWORD),
    "MAIL_DEFAULT_SENDER": os.environ.get("MAIL_USERNAME", env.MAIL_USERNAME),
}

client_config = {
    "installed": {
        "client_id": os.environ.get("GOOGLE_CLIENT_ID", env.GOOGLE_CLIENT_ID),
        "project_id": os.environ.get("GOOGLE_PROJECT_ID", env.GOOGLE_PROJECT_ID),
        "auth_uri": os.environ.get("GOOGLE_AUTH_URI", env.GOOGLE_AUTH_URI),
        "token_uri": os.environ.get("GOOGLE_TOKEN_URI", env.GOOGLE_TOKEN_URI),
        "auth_provider_x509_cert_url": os.environ.get("GOOGLE_AUTH_PROVIDER", env.GOOGLE_AUTH_PROVIDER),
        "client_secret": os.environ.get("GOOGLE_CLIENT_SECRET", env.GOOGLE_CLIENT_SECRET),
        "redirect_uris": ["urn:ietf:wg:oauth:2.0:oob", "http://localhost"]
    }
}

MODE = env.MODE
if MODE == "DEBUG":

    # These are good for development so CSS is not saved,
    # but not for production, I guess.
    config.update({
        "TEMPLATES_AUTO_RELOAD": True,
        "SEND_FILE_MAX_AGE_DEFAULT": 0,
    })
