"""
This module is for loading and creating application-wide configurations.
"""

import os
import configparser
from sqlalchemy import create_engine


CURRENT_DIR = os.path.dirname(__file__)

# TODO: Consider using .env files & libs
# Load configs from the config file
config = configparser.ConfigParser()
config.read(os.path.abspath(os.path.join(CURRENT_DIR, 'config.txt')))

# Create a connection to the database
engine = create_engine(config.get('database', 'con'))

# Secret key for user sessions
# https://stackoverflow.com/a/42579388/6655150
SECRET_KEY = os.urandom(16)

# Database & session configuration for the apps
db_config = {
    "SECRET_KEY": SECRET_KEY,
    "SQLALCHEMY_DATABASE_URI": config.get('database', 'con'),
    "SQLALCHEMY_TRACK_MODIFICATIONS": False
}
