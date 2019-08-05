from users_mgt import User as BaseUser
from flask_login import UserMixin

# Overwrites / extends the User class which represents
# the DB model so that it can be used with the login manager
class User(UserMixin, BaseUser):
    pass