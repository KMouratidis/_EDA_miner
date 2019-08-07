"""
SQL models for the whole app should be defined here. If your model needs a \
lot of custom logic, feel free to define most of it in its own file and \
either bring the last part here or subclass it or somehow include it here.
"""

from users_mgt import User as BaseUser
from flask_login import UserMixin


# Overwrites / extends the User class which represents
# the DB model so that it can be used with the login manager
class User(UserMixin, BaseUser):
    pass
