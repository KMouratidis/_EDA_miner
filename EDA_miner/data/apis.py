"""
This module defines the interface for connecting to APIs. \
It renders the appropriate layout according to the tab chosen.

Global Variables:
    - API_Options: Generate the layout for connecting to APIs.

Dash callbacks:
    - api_connect: Render the appropriate view for the chosen API.
    - render_api_login_form: Render the appropriate login form.
    - parse_credentials (multiple): Create callbacks for every API \
                                    login form, based on their \
                                    connectors' function arguments.
    - get_users_tweets:
    - get_reddit_posts:
    - get_users_ganalytics:

Notes to others:
    You should probably not write code here, UNLESS you first \
    defined a new connection to an API (also update View module). \
    Remember to include the elements necessary for the app to \
    function correctly (see `debugger_layout`), or feel free to \
    rework the whole thing if you can.
"""

from dash.dependencies import Input, Output, State
import dash_core_components as dcc
import dash_html_components as html
from dash.exceptions import PreventUpdate

from .server import app, redis_conn
from .data_utils.api_connectors import api_connect, connectors_mapping

import dill
from inspect import getfullargspec
from flask_login import current_user


API_Options = html.Div(children=[
    html.H4("Connect to an API from the list:"),

    html.Div(children=[
        dcc.Tabs(id="api_choice", value='twitter', children=[
            dcc.Tab(label='Twitter', value='twitter',
                    id="twitter_api"),
            dcc.Tab(label='Google Sheets', value='gsheets',
                    id="gsheets_api"),
            dcc.Tab(label='Reddit', value='reddit',
                    id="reddit_api"),
            dcc.Tab(label='Quandl', value='quandl',
                    id="quandl_api"),
            dcc.Tab(label='Spotify', value='spotify',
                    id="spotify_api"),
            dcc.Tab(label='Google Analytics', value='ganalytics',
                    id="ganalytics_api"),
        ]),
    ]),

    html.Div(id="api_login_form"),
    html.Div(id="api_user_interface"),
])


# Responsible for
@app.callback(Output('api_login_form', 'children'),
              [Input('api_choice', 'value')])
def render_api_login_form(api_choice):
    """
    Render the appropriate login form. It takes the choice of API and \
    searches the mappings for the layout. A different layout is returned \
    accoring to login status.

    Args:
        api_choice (str): One of the supported APIs.

    Returns:
        A Dash element or list of elements.
    """

    user_id = current_user.username

    connection = redis_conn.get(f"{user_id}_connection_{api_choice}")
    if connection is not None:
        connection = dill.loads(connection)
    else:
        # Default connection (login state)
        connection = connectors_mapping[api_choice]()

    return connection.render_layout()


for api, selected_api in connectors_mapping.items():
    @app.callback([Output(f'{api}_UI', 'children'),
                   Output(f'{api}_login_form', 'style')],
                  [Input(f'{api}_connect_button', 'n_clicks')],
                  [State("api_choice", "value")] + [
                      State(f"{api}_{var}", "value")
                      for var in getfullargspec(selected_api.connect).args[1:]
                  ])
    def parse_credentials(n_clicks, api_choice, *func_params):
        """
        Create callbacks for every API login form, based on their \
        connectors' function arguments. This reads the various connect \
        functions and gets their arguments. **Note that the first argument \
        is `self` so we need the rest of the arguments.

        Args:
            n_clicks (int): Number of button clicks.
            api_choice (str): One of the supported APIs.
            *func_params (list): Depending on the selected api and its \
                                 connector function, the list of arguments \
                                 it needs to receive, in order.

        Returns:
            A Dash element or list of elements.
        """

        if n_clicks < 1:
            raise PreventUpdate()

        connection = api_connect(api_choice, *func_params)
        if connection.state == "authenticated":
            # Success logging in
            return connection.render_layout(), {"display": "none"}

        else:
            raise PreventUpdate()


# Callback that handles what happens with the Twitter UI
@app.callback(Output("twitter_results", "children"),
              [Input("get_twitter", "n_clicks")],
              [State("twitter_accname", "value")])
def get_users_tweets(n_clicks, accname):
    """
    Create the interface to use Twitter API and fetch tweets.

    Args:
        n_clicks (int): Number of button clicks
        accname (str): The twitter account handle to fetch tweets from.

    Returns:
        A list of Dash elements.
    """

    user_id = current_user.username

    if accname is None:
        return [html.H4("Missing input choices.")]

    if n_clicks > 0:
        # Get the connection. Redis key schema reminder:
        # {user_id}_{data|connection|schema|has_connected}_{source}_{name}
        connection = dill.loads(redis_conn.get(f"{user_id}_connection_twitter"))
        # Fetch topics from the subreddit
        sample = connection.fetch_data(accname)
        # Display the first few rows
        return connection.pretty_print(sample)

    else:
        raise PreventUpdate()


@app.callback(Output("reddit_results", "children"),
              [Input("get_reddit", "n_clicks")],
              [State("reddit_subreddit", "value"),
               State("reddit_ntopics", "value")])
def get_reddit_posts(n_clicks, subreddit, ntopics):
    """
    For the Reddit API, allow the user to specify a subreddit \
    to get data from.

    Args:
        n_clicks (int): Number of times button was clicked.
        subreddit (str): The name of the subreddit.
        ntopics (int): Max number of topics to fetch.

    Returns:
        list: A list of dash components.
    """

    user_id = current_user.username

    if (subreddit is None) or (ntopics is None):
        return [html.H4("Missing input choices.")]

    if n_clicks > 0:
        # Get the connection
        connection = dill.loads(redis_conn.get(f"{user_id}_connection_reddit"))
        # Fetch topics from the subreddit
        sample = connection.fetch_data(subreddit, ntopics)
        # Display the first few topics
        return connection.pretty_print(sample)

    else:
        return [html.H4("No data to display.")]


# Callback that handles what happens with the Google Spreadsheets UI
@app.callback(Output("gsheets_results", "children"),
              [Input("get_gsheets", "n_clicks")],
              [State("gsheets_gspread_key", "value")])
def get_users_gspread(n_clicks, gspread_key):

    user_id = current_user.username

    if gspread_key is None:
        return [html.H4("Missing input choices.")]

    if n_clicks > 0:
        # Get the connection
        connection = dill.loads(redis_conn.get(f"{user_id}_connection_gsheets"))
        # Fetch topics from the subreddit
        sample = connection.fetch_data(gspread_key)
        # Display the first few rows
        return connection.pretty_print(sample)

    else:
        return [html.H4("No data to display.")]


# Callback that handles what happens with the Google Analytics UI
@app.callback(Output("ganalytics_results", "children"),
              [Input("get_ganalytics", "n_clicks")],
              [State("ganalytics_metrics", "value")])
def get_users_ganalytics(n_clicks, metrics):
    """
    Create the interface to use Google Analytics API and fetch metrics.

    Args:
        n_clicks (int): Number of button clicks
        metrics (str/list): The metrics to fetch.

    Returns:
        A list of Dash elements.
    """

    user_id = current_user.username

    if metrics is None:
        raise PreventUpdate()

    if n_clicks > 0:
        # TODO: Why have this requester here if below you do your
        #       own request?!
        # Get the API handle
        connection = dill.loads(redis_conn.get(f"{user_id}_connection"
                                               f"_ganalytics"))

        # Fetch topics from the ganalytics service
        sample = connection.fetch_data(metrics)
        # Display the first few rows
        return connection.pretty_print(sample)
    else:
        return [html.H4("No data to display.")]

