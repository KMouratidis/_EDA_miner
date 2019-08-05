from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, validators
from wtforms.fields.html5 import EmailField


# TODO: Correct forms

class LoginForm(FlaskForm):
    username = StringField("Username", validators=[validators.DataRequired()])

    password = PasswordField("Password", validators=[validators.DataRequired()])

    submit = SubmitField('Sign In')


class RegisterForm(FlaskForm):
    username = StringField("Username", validators=[validators.DataRequired()])

    email = EmailField("Email", validators=[validators.Email(),
                                            validators.DataRequired()])

    password = PasswordField("Password", validators=[validators.DataRequired()])

    confirm_password = PasswordField("Confirm password",
                                     validators=[validators.DataRequired()])

    submit = SubmitField('Sign In')
