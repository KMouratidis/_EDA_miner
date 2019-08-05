from flask import Flask, redirect, render_template
from flask_login import login_user, logout_user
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
    return """
        Hello!
        <a href="/login">Login first!</a>
    """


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

                return render_template("login.html", success=True)

    return render_template("login.html", form=form)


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


