"""
This module defines the interface for connecting to APIs.
It renders the appropriate layout according to the tab chosen.

Dash callbacks:
    - api_connect: Render the appropriate view for the chosen API.

Notes to others:
    You should probably not write code here, UNLESS you first
    defined a new connection to an API (also update View module).
    Remember to include the elements necessary for the app to
    function correctly (see `debugger_layout`), or feel free to
    rework the whole thing if you can.
"""

from dash.dependencies import Input, Output, State
import dash_core_components as dcc
import dash_html_components as html
from dash.exceptions import PreventUpdate

from server import app
from utils import r, parse_contents
from apps.data.data_utils import api_layouts, api_connectors

import base64
import json
import pickle
import quandl
################## Private start ##################
from flask_login import current_user
################## Private end ##################


API_Options = html.Div(children=[
    html.H4("Connect to an API from the list:"),

    html.Div(children=[
        dcc.Tabs(id="api_choice", value='twitter_api', children=[
            dcc.Tab(label='Twitter', value='twitter_api',
                    id="twitter_api"),
            dcc.Tab(label='Google Sheets', value='gsheets_api',
                    id="gsheets_api"),
            dcc.Tab(label='Reddit', value='reddit_api',
                    id="reddit_api"),
            dcc.Tab(label='Quandl', value='quandl_api',
                    id="quandl_api"),
            dcc.Tab(label='Spotify', value='spotify_api',
                    id="spotify_api"),
        ]),
    ]),

    html.Div(id="api_login_form", children=[
        *api_layouts.debugger_layout,
    ]),
])


@app.callback(Output('api_login_form', 'children'),
              [Input('api_choice', 'value'),
               Input('connect_button', 'n_clicks')],
              [State("user_id", "children"),
               State("input1", "value"),
               State("input2", "value"),
               State("input3", "value"),
               State("input4", "value")])
def api_connect(api_choice, n_clicks, user_id,
                input1, input2, input3, input4):
    """
    Render the appropriate view for the chosen API.

    Args:
        api_choice (str): Value from the tabs.
        n_clicks (int): Number of times button was clicked.
        user_id (str): Session/user id.
        input1 (str): API-specific credential or value.
        input2 (str): API-specific credential or value.
        input3 (str): API-specific credential or value.
        input4 (str): API-specific credential or value.

    Returns:
        list: A list of dash components.

    Further details:
        Depending on the tab choice, provide the appropriate form.
        This callback is also responsible for adding the submit button
        if necessary. When a user selects a tab where they have already
        connected then an appropriate message is returned.
    """

    ################## Private start ##################
    if user_id == "<registered_user>":
        # if the user is a registered user, override their
        # name for use within this function
        user_id = current_user.username
    ################## Private end ##################

    connected = r.get(f"{user_id}_{api_choice}") is not None

    if api_choice == "twitter_api":
        if connected:
            # interface after successfully connecting

            return [
                html.Br(),
                dcc.Input(id="twitter_account_name", placeholder="Enter a twitter handle name"),
                html.Button("Fetch tweets!", id="get_tweets_username", n_clicks=0),
                html.Div(id="twitter_results"),
            ]

        else:
            return api_layouts.twitter_layout

    elif api_choice == "gsheets_api":
        if n_clicks >= 1:
            api_connectors.google_sheets_connect(input1, input2, user_id)
            return api_layouts.success_message("Google Sheets")

        else:
            return api_layouts.gsheets_layout

    elif api_choice == "reddit_api":

        if n_clicks >= 1:
            api_connectors.reddit_connect(input1, input2, user_id)
            return api_layouts.success_message("Reddit")

        else:
            return api_layouts.reddit_layout

    elif api_choice == "quandl_api":
        if n_clicks >= 1:
            # Does't exactly need an authentication function
            quandl.ApiConfig.api_key = input1

            r.set(f"{user_id}_{api_choice}", "true")
            r.set(f"{user_id}_{api_choice}_{input2}",
                  pickle.dumps(quandl.get(input2)))

            # TODO: This needs revisiting for allowing user to add
            # multiple datasets
            return api_layouts.success_message("Quandl")

        else:
            return api_layouts.quandl_layout

    elif api_choice == "spotify_api":
        if n_clicks >= 1:
            api_connectors.spotify_connect(input1, input2, user_id)
            return api_layouts.success_message("Spotify")

        else:
            return api_layouts.spotify_layout

    elif connected:
        # None of the above, but is connected (i.e. not implemented)
        return [
            html.H4("Connected previously"),
            *api_layouts.debugger_layout,
        ]
    else:
        return [
            html.H4(f"{api_choice} not yet implemented"),
            html.H4("Debug element, please ignore"),
            *api_layouts.debugger_layout,
        ]


@app.callback([Output('twitter_results_upload', 'children'),
               Output('upload_twitter_credentials', 'style')],
              [Input('upload_twitter_credentials', 'contents')],
              [State('upload_twitter_credentials', 'filename'),
               State('upload_twitter_credentials', 'last_modified'),
               State("user_id", "children")])
def parse_twitter_credentials(contents, names, dates, user_id):
    """
    Load and store the uploaded data.

    Args:
        contents (list(bytes)): The file contents that need to \
                                        be parsed.
        names (list(str)): The original filenames.
        dates (list(str)): The modification (?) dates of files.
        user_id (str): Session/user id.

    Returns:
        list: A list of dash components.
    """

    ################## Private start ##################
    if user_id == "<registered_user>":
        # if the user is a registered user, override their
        # name for use within this function
        user_id = current_user.username
    ################## Private end ##################

    style = {}
    if contents is not None:
        content_type, content_string = contents.split(',')

        credentials = json.loads(base64.b64decode(content_string).decode())
        credentials.update({"user_id": user_id})
        api_connectors.twitter_connect(**credentials)

        style.update({"display": "none"})

    return [
            html.Br(),
            dcc.Input(id="twitter_account_name", placeholder="Enter a twitter handle name"),
            html.Button("Fetch tweets!", id="get_tweets_username", n_clicks=0),
            html.Div(id="twitter_results"),

            *api_layouts.debugger_layout
        ], style



@app.callback(Output("twitter_results", "children"),
              [Input("get_tweets_username", "n_clicks")],
              [State("twitter_account_name", "value"),
               State("user_id", "children")])
def get_users_tweets(n_clicks, acc_name, user_id):

    ################## Private start ##################
    if user_id == "<registered_user>":
        # if the user is a registered user, override their
        # name for use within this function
        user_id = current_user.username
    ################## Private end ##################

    if n_clicks > 0:
        api = pickle.loads(r.get(f"{user_id}_twitter_api_handle"))

        # TODO: This is a great place to add set a TIMEOUT
        # lookup if the data already exist
        query = r.get(f"{user_id}_twitter_data_{acc_name}")
        if query is None:
            query = api.GetUserTimeline(screen_name=acc_name)
            r.set(f"{user_id}_twitter_data_{acc_name}", pickle.dumps(query))
        else:
            query = pickle.loads(query)

        return [html.P(str(status.text)) for status in query]

    else:
        raise PreventUpdate()


