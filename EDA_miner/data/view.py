"""
This module provides views for the data (tables, lists of tweets, etc).

Global Variables:
    - View_Options: Generate the layout for inspecting available datasets.

Functions:
    - get_available_choices: Get datasets available to user.

Dash callbacks:
    - display_subdataset_choices: Show/hide input field for Quandl API.
    - render_table: Create a display for the chosen dataset.
    - display_reddit_posts: For the Reddit API, allow the user to \
                            specify a subreddit to get data from.

Note to others:
    You should probably not write code here, UNLESS you defined a \
    new connection to an API, or are doing refactoring.
"""

from dash.dependencies import Input, Output, State
import dash_core_components as dcc
import dash_html_components as html

import dash_table
import dash_bootstrap_components as dbc

from .server import app, r
from utils import create_table, get_dataset_options

import pickle
import dill
from flask_login import current_user


def View_Options():
    """
    Generate the layout for inspecting available datasets.

    Returns:
        A Dash element or list of elements.
    """

    options = get_dataset_options(r)
    available_choices = html.Div(dcc.Dropdown(options=options,
                                              id="dataset_key"),
                                 className="horizontal_dropdowns")

    return [
        html.Br(),
        available_choices,

        dcc.Input(id="dataset_name", style={"display": "none"}),

        html.Div(id="table_view", children=[
            dash_table.DataTable(id='table'),
        ]),
    ]


# TODO: This might need to be removed (or updated)
@app.callback(Output("dataset_name", "style"),
              [Input("dataset_key", "value")])
def display_subdataset_choices(dataset_key):
    """
    Show/hide input field for Quandl API.

    Args:
        dataset_key (str): Value from the dropdown. It is the Redis \
                           key for the dataset.

    Returns:
        dict: CSS style.
    """

    if "quandl" in dataset_key:
        return {"display": "inline"}
    else:
        return {"display": "none"}


@app.callback(Output("table_view", "children"),
              [Input("dataset_key", "value")])
def render_table(dataset_key):
    """
    Create a display for the chosen dataset.

    Args:
        dataset_key (str): Value from the dropdown. It is the Redis \
                           key for the dataset.

    Returns:
        list: A list of dash components.
    """

    if dataset_key is None:
        return [html.H4("Nothing selected.")]

    df = dill.loads(r.get(dataset_key))

    if "twitter" in dataset_key:
        return [html.H5(tweet) for tweet in df]

    elif "reddit" in dataset_key:
        # No need to get the api here
        # TODO: But maybe this change?

        return [
            html.H4("Write the name of a subreddit:"),
            dcc.Input(id="subreddit_choice", type="text", value="",),
            html.Button("Gimme dem reddits", id="reddit_submit"),

            html.Br(),
            html.Br(),
            html.Div(id="subreddit_posts"),
        ]

    elif "spotify" in dataset_key:
        raise NotImplementedError("This needs to go to apis.py")
        # TODO: MOVE THIS AWAY FROM HERE!!!!!!
        # spotify = pickle.loads(r.get(f"{user_id}_{api_choice}_handle"))
        # top_playlists = spotify.category_playlists("toplists")["playlists"]["items"]
        #
        # posts = [
        #     html.Div([
        #         dbc.Card([
        #             dbc.CardHeader([
        #                 html.H4(playlist["name"]),
        #                 html.A("listen on Spotify",
        #                        href=playlist["external_urls"]["spotify"]),
        #             ]),
        #             dbc.CardBody([
        #                 dbc.CardTitle(f"Owner: {playlist['owner']['display_name']}"),
        #                 dbc.CardText(f"{playlist['tracks']['total']} total tracks"),
        #             ]),
        #         ]),
        #         html.Br(),
        #     ]) for playlist in top_playlists
        # ]
        # return posts

    else:
        # Quandl, user, example, or other datasets...
        return [
            html.Br(),
            create_table(df),
        ]


@app.callback(Output("subreddit_posts", "children"),
              [Input("reddit_submit", "n_clicks")],
              [State("subreddit_choice", "value")])
def display_reddit_posts(n_clicks, subreddit_choice):
    """
    For the Reddit API, allow the user to specify a subreddit \
    to get data from.

    Args:
        n_clicks (int): Number of times button was clicked.
        subreddit_choice (str): The name of the subreddit.

    Returns:
        list: A list of dash components.
    """

    user_id = current_user.username

    if n_clicks is not None and n_clicks >=1:
        if subreddit_choice is not None:

            api = pickle.loads(r.get(f"{user_id}_reddit_api_handle"))
            subreddit = api.subreddit(subreddit_choice)

            posts = [
                html.Div([
                    dbc.Card([
                        dbc.CardHeader([
                            html.H4(post.title),
                            html.A("view at reddit", href=post.permalink),
                        ]),
                        dbc.CardBody([
                            html.H5(f"Written by {post.author.name}, "
                                    f"score: {post.score}",
                                    className='card-title'),
                            html.P(dcc.Markdown(post.selftext),
                                   className="card-text"),
                        ]),
                    ]),
                    html.Br(),
                ]) for post in subreddit.hot(limit=5)
            ]
            return posts

        else:
            return [html.H4("No subreddit choice")]

    else:
        return [html.H4("No reddit data to display.")]
