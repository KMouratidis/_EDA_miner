"""
Flask app handling the home page and redirection.
"""

from flask import Flask, redirect, render_template
from flask_login import login_user, logout_user, current_user, login_required
from werkzeug.security import check_password_hash

from models import User
from forms import LoginForm, RegisterForm


flask_app = Flask(__name__)

# TODO: These are good for development to CSS is not saved,
#       but not for production, I guess.
flask_app.config["TEMPLATES_AUTO_RELOAD"] = True
flask_app.config['SEND_FILE_MAX_AGE_DEFAULT'] = 0


# The actual Flask app

@flask_app.route("/")
def index():
    return render_template("base.html")


@flask_app.route("/login/", methods=["GET", "POST"])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        username = form.username.data
        password = form.password.data

        user = User.query.filter_by(username=username).first()
        if user:
            if check_password_hash(user.password, password):
                login_user(user)
                return redirect(f"/user/{username}")

    return render_template("login.html", form=form)


@flask_app.route("/logout/")
@login_required
def logout():
    if current_user.is_authenticated:
        logout_user()

        return redirect("/")

    return redirect("/login")


@flask_app.route("/user/<string:username>")
@login_required
def user_profile(username):
    user = User.query.filter_by(username=username).first()
    return render_template("profile.html", user=user)