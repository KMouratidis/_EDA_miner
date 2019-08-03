"""
This module takes care of the menu and choices provided when the \
"Data view" high-level tab is selected.

Dash callbacks:
    - tab_subpages: Given the low-level tab choice, render the \
                    appropriate view.

Notes to others:
    You should probably not write code here, unless you are defining \
    a new level-2 tab. Here you can find find functionality to either \
    upload your data, connect to an API, or view/edit already uploaded \
    data. Implementations go to their own modules down the package \
    hierarchy, in `apps.data`.
"""

from dash import Dash

from redis import Redis


r = Redis()

# TODO: FIX THIS. These need to be parameters to a high-level module
external_stylesheets = ["https://use.fontawesome.com/releases/v5.8.1/css/all.css",
                        "https://stackpath.bootstrapcdn.com/bootstrap/4.3.1/css/bootstrap.min.css"]

app = Dash(__name__, external_stylesheets=external_stylesheets,
           requests_pathname_prefix="/data/")

app.config["suppress_callback_exceptions"] = True
