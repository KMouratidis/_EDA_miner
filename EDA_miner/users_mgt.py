"""
This module is responsible for creating the database storing the users, \
and defining actions for user management. **DO NOT USE THIS USER CLASS**, \
unless you know what you're doing (probably working with the SQL model). \
Usually, though, you would want to use the sub-classed User from `models.py`.
"""

from sqlalchemy import Table
from sqlalchemy.sql import select
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash
from config import engine

db = SQLAlchemy()


class User(db.Model):
    """
    ORM class for the user.

    TODO:
        Should add more stuff here.
    """

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(15), unique=True)
    password = db.Column(db.String(80))
    email = db.Column(db.String(50), unique=True)


User_tbl = Table('user', User.metadata)


def add_user(username, password, email):
    """
    Create new user in the database.

    Args:
        username (str): User name. Case-sensitive & unique.
        password (str): User password. Ensure strength during registration.
        email (str): A validated email address.

    Returns:
        None
    """

    hashed_password = generate_password_hash(password, method='sha256')

    ins = User_tbl.insert().values(
        username=username, password=hashed_password, email=email)

    conn = engine.connect()
    conn.execute(ins)
    conn.close()


def del_user(username):
    """
    Delete a user from the database.

    Args:
        username (str): User name. Does not handle logic.

    Returns:
        None
    """

    delete = User_tbl.delete().where(User_tbl.c.username == username)

    conn = engine.connect()
    conn.execute(delete)
    conn.close()


def show_users():
    """
    Prints the list of available users.

    Returns:
        None
    """

    select_st = select([User_tbl.c.username, User_tbl.c.email])

    conn = engine.connect()
    rs = conn.execute(select_st)

    for row in rs:
        print(row)

    conn.close()


if __name__ == "__main__":
    try:
        User_tbl.drop()

    except:
        print("No table to drop")

    # Create the user
    User.metadata.create_all(engine)
    add_user("admin", "admin", "admin@admin.com")
