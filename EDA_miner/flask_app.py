from flask import Flask, redirect


flask_app = Flask(__name__, )

@flask_app.route("/")
def index():
    return """
        Hello!
        <a href="/dash">Dash</a>
    """
