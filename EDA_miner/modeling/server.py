from dash import Dash

from redis import Redis

r = Redis()

# TODO: FIX THIS. These need to be parameters to a high-level module
external_stylesheets = ["https://use.fontawesome.com/releases/v5.8.1/css/all.css",
                        "https://stackpath.bootstrapcdn.com/bootstrap/4.3.1/css/bootstrap.min.css"]

app = Dash(__name__, external_stylesheets=external_stylesheets,
           requests_pathname_prefix="/modeling/",
           assets_external_path="http://127.0.0.1:8000/static/")

app.config["suppress_callback_exceptions"] = True
