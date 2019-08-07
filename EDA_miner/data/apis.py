"""
This module defines the interface for connecting to APIs. \
It renders the appropriate layout according to the tab chosen.

Global Variables:
    - API_Options: Generate the layout for connecting to APIs.

Dash callbacks:
    - api_connect: Render the appropriate view for the chosen API.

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

from utils import save_schema
from .server import app, redis_conn
from .data_utils import api_connectors
from .data_utils.schema_heuristics import infer_types
from .data_utils.api_layouts import logins_ui_mapping

import requests
import pandas as pd
import dill
import twitter
import json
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


# Responsible for rendering the available login form
@app.callback(Output('api_login_form', 'children'),
              [Input('api_choice', 'value')])
def render_api_login_form(api_choice):

    user_id = current_user.username

    if redis_conn.keys(f"{user_id}_hasconnected_{api_choice}") is not None:
        # Previously connected
        return logins_ui_mapping[api_choice][1]
    else:
        return logins_ui_mapping[api_choice][0]


# Create callbacks for every API login form, based on
# their connectors' function arguments
for api, func in api_connectors.connectors_mapping.items():
    @app.callback([Output(f'{api}_UI', 'children'),
                   Output(f'{api}_login_form', 'style')],
                  [Input(f'{api}_connect_button', 'n_clicks')],
                  [State("api_choice", "value")] + [
                      State(f"{api}_{var}", "value")
                      for var in getfullargspec(func).args
                  ])
    def parse_credentials(n_clicks, api_choice, *func_params):

        user_id = current_user.username

        success = api_connectors.api_connect(api_choice, user_id, *func_params)
        if success:
            # Success logging in
            return logins_ui_mapping[api_choice][1], {"display": "none"}

        else:
            raise PreventUpdate()


# Callback that handles what happens with the Twitter UI
@app.callback(Output("twitter_results", "children"),
              [Input("get_tweets_username", "n_clicks")],
              [State("twitter_account_name", "value")])
def get_users_tweets(n_clicks, acc_name):

    user_id = current_user.username

    if n_clicks > 0:
        # Get the API handle. Redis key schema reminder:
        # {user_id}_{data|apihandle|schema}_{source}_{name}
        api_handle = dill.loads(redis_conn.get(f"{user_id}_apihandle_twitter"))

        # TODO: This is a cache so consider a better implementation.
        df = redis_conn.get(f"{user_id}_data_twitter_{acc_name}")
        if df is None:
            try:
                # Get the tweets
                query = api_handle.GetUserTimeline(screen_name=acc_name)
                tweets = [str(status.text) for status in query]

                # Create a DataFrame, take a sample
                df = pd.DataFrame(tweets, columns=["tweets"])
                sample = df.sample(n=50, replace=True)

                # Infer and save the schema
                types, subtypes = infer_types(sample, is_sample=True)
                save_schema(f"{user_id}_schema_twitter_{acc_name}",
                            types=types, subtypes=subtypes,
                            head=sample.head(),
                            redis_conn=redis_conn)

                # TODO: These are data that can easily be stored in
                #       an SQL database with columns:
                #       (user_id, acc_name, tweet, ...)
                # Save the data, but expire the retrieved tweets
                # cache in one hour.
                redis_conn.set(f"{user_id}_data_twitter_{acc_name}",
                      dill.dumps(df), ex=3600)

            except twitter.error.TwitterError as e:
                # TODO: Do better user feedback
                print(e)
                raise PreventUpdate()

        else:
            df = dill.loads(df)

        return [html.P(tweet) for tweet in df]

    else:
        raise PreventUpdate()


# Callback that handles what happens with the Google Analytics UI
@app.callback(Output("ganalytics_results", "children"),
              [Input("get_ganalytics_metrics", "n_clicks")],
              [State("ganalytics_metrics", "value")])
def get_users_ganalytics(n_clicks, metrics):

    user_id = current_user.username

    if metrics is None:
        raise PreventUpdate()

    if n_clicks > 0:
        # TODO: Why have this requester here if below you do your
        #       own request?!
        # Get the API handle
        requester = redis_conn.get(f"{user_id}_apihandle_ganalytics")
        if requester is None:
            raise ValueError("No requester!! Not connected?")

        if not isinstance(metrics, list):
            metrics = [metrics]

        # Ask the ganalytics service to fetch the user's metrics
        response = requests.get(f"http://127.0.0.1:5000/{user_id}/{','.join(metrics)}")

        # Parse the results and reformat them
        results = json.loads(response.text)
        for metric in metrics:
            data = results["data"][metric]

            # TODO: This signifies duplication of storage. The other
            #       server already stores the results in a redis cache
            #       but we cannot remove this because other parts of the
            #       code depend on this storage. Consider reworking the
            #       REST API, but using the same database for 2 servers
            #       is an anti-pattern for micro-services architectures.
            # TODO 2: Maybe that isn't so bad, I guess?
            redis_conn.set(f"{user_id}_data_ganalytics_{metric}",
                  dill.dumps(data), ex=3600)

        return [
            html.Br(),
            html.P(str(results))
        ]

    else:
        raise PreventUpdate()
