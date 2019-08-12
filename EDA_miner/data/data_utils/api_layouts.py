"""
This module collects the layouts for connecting to the various APIs.

Functions:
    - success_message: Notify the user for successful connection.

Global variables:
    - twitter_layout: 4 input fields and a button.
    - gsheets_layout: 2 input fields and a button.
    - reddit_layout: 2 input fields and a button.
    - quandl_layout: 2 input fields and a button.
    - spotify_layout: 2 input fields and a button.

Notes to others:
    You should probably not write code here, unless adding \
    a new API connection.

    IMPORTANT: When designing layouts ALWAYS pre-append the input \
    elements with the API name, and ALWAYS name each input id \
    according to the names of the variables of the respective API \
    connector.
"""

import dash_core_components as dcc
import dash_html_components as html
import dash_daq as daq

import dash_bootstrap_components as dbc

from ..server import redis_conn, cache
from .schema_heuristics import infer_types
from .ganalytics_metrics import all_metrics
from utils import save_schema
from exceptions import UnexpectedResponse

import twitter
import praw
import gspread
from oauth2client.service_account import ServiceAccountCredentials
from spotipy import util, Spotify
import quandl
import json
import requests
import dill
import pandas as pd


def success_message(api):
    """
    Utility to provide feedback on successful connections.

    Args:
        api (str): Name / key of the API.

    Returns:
        list: A list of Dash elements.
    """

    return [
        html.H4(f"Successfully connected to the {api} API."),
        html.Br(),
    ]


# Abstract base class
class APIConnection:
    def __init__(self, user_id=None):
        self.state = "login"
        self.user_id = user_id
        self.api = None

    def render_layout(self):
        if self.state == "login":
            return self.login_layout

        elif self.state == "authenticated":
            return self.success_layout

        else:
            return [html.Div("Unknown state, something went wrong")]

    def connect(self, *args, **kwargs):
        """
        Connect, save the API object, and change state
        """
        raise NotImplementedError

    def fetch_data(self, *args, **kwargs):
        """
        Get data and return a preview
        """
        raise NotImplementedError

    @property
    def login_layout(self):
        """
        Dash layout to login
        """
        raise NotImplementedError

    @property
    def success_layout(self):
        """
        Dash layout after successful login, and menu to fetch data.
        """
        raise NotImplementedError

    @staticmethod
    def pretty_print(data):
        """
        Dash layout for preview
        """
        raise NotImplementedError


class TwitterAPI(APIConnection):

    def connect(self, consumer_key, consumer_secret, access_token_key,
                access_token_secret, *, sleep_on_rate_limit=True):
        """
        Connect to Twitter API.
        """

        api = twitter.Api(consumer_key=consumer_key,
                          consumer_secret=consumer_secret,
                          access_token_key=access_token_key,
                          access_token_secret=access_token_secret,
                          sleep_on_rate_limit=sleep_on_rate_limit)
        api.VerifyCredentials()

        self.api = api
        self.state = "authenticated"

    @cache.memoize(10*60)
    def fetch_data(self, acc_name):
        query = self.api.GetUserTimeline(screen_name=acc_name)
        tweets = [str(status.text) for status in query]

        # Create a DataFrame, take a sample
        df = pd.DataFrame(tweets, columns=["tweets"])
        sample = df.sample(n=50, replace=True)

        # Infer and save the schema
        types, subtypes = infer_types(sample, is_sample=True)
        save_schema(f"{self.user_id}_schema_twitter_{acc_name}",
                    types=types, subtypes=subtypes,
                    head=sample.head(),
                    redis_conn=redis_conn)

        # TODO: These are data that can easily be stored in
        #       an SQL database with columns:
        #       (user_id, acc_name, tweet, ...)
        #       We can use Redis to only keep the most recent.
        #       Expiring them is only temporary.
        # Save the data, but expire the retrieved tweets
        # cache in one hour.
        redis_conn.set(f"{self.user_id}_data_twitter_{acc_name}",
                       dill.dumps(df), ex=3600)

        return df.head()

    @property
    def login_layout(self):
        return [
            html.Div(id="twitter_login_form", children=[
                html.H5("Consumer key"),
                dcc.Input(id="twitter_consumer_key", type="text"),

                html.H5("Consumer Secret"),
                dcc.Input(id="twitter_consumer_secret", type="text"),

                html.H5("Access Token"),
                dcc.Input(id="twitter_access_token_key", type="text"),

                html.H5("Access Token Secret"),
                dcc.Input(id="twitter_access_token_secret", type="text"),

                html.Button("Connect!", id="twitter_connect_button",
                            style={"display": "inline"}, n_clicks=0),
            ]),

            html.Div(id="twitter_UI"),
        ]

    @property
    def success_layout(self):
        return [
            html.Br(),
            dcc.Input(id="twitter_accname", placeholder="Enter a twitter handle name"),
            html.Button("Fetch tweets!", id="get_twitter", n_clicks=0),
            html.Div(id="twitter_results"),
        ]

    @staticmethod
    def pretty_print(df):
        return [html.P(tweet) for (i, tweet) in df.iterrows()]


class GSheetsAPI(APIConnection):

    # TODO: FIX! This currently cannot be pickled.
    def connect(self, credentials_file):
        """
        Connect to Google Sheets API.
        """

        scope = ['https://spreadsheets.google.com/feeds',
                 'https://www.googleapis.com/auth/drive']

        # load credentials from file
        credentials = (ServiceAccountCredentials
                       .from_json_keyfile_name(credentials_file, scope))
        # create an interface to google
        gc = gspread.authorize(credentials)

        self.api = gc
        self.state = "authenticated"

    @cache.memoize(15 * 60)
    def fetch_data(self, gspread_key):

        # Connect to a certain spreadsheet, using it's key
        # e.g. full address: https://docs.google.com/spreadsheets/d/1802UymlFPQE2uvk_T8XI3kX1kWniYOngS6sQSnXoe2U/
        # remember to either allow the service account's email (see the
        # authorization .json file) to access the spreadsheet or to allow
        # access to everyone who has a link (or both)
        spreadsheet = self.api.open_by_key(gspread_key)
        ws = spreadsheet.get_worksheet(0)
        data = ws.get_all_values()

        # Create a DataFrame, and save it
        df = pd.DataFrame(data[1:], columns=data[0])
        redis_conn.set(f"{self.user_id}_data_gsheets_{gspread_key}",
                       dill.dumps(df))

        # Take a sample, infer and save the schema
        sample = df.sample(n=50, replace=True)
        types, subtypes = infer_types(sample, is_sample=True)
        save_schema(f"{self.user_id}_schema_gsheets_{gspread_key}",
                    types=types, subtypes=subtypes,
                    head=sample.head(),
                    redis_conn=redis_conn)

        return df.head()

    @property
    def login_layout(self):
        return [
            html.Div(id="gsheets_login_form", children=[
                html.H5("Credentials file path"),
                dcc.Input(id="gsheets_credentials_file", type="text"),

                html.Button("Connect!", id="gsheets_connect_button",
                            style={"display": "inline"}, n_clicks=0),
            ]),

            html.Div(id="gsheets_UI"),
        ]

    @property
    def success_layout(self):
        return [
            html.H5("Spreadsheet key:"),
            dcc.Input(id="gsheets_gspread_key", type="text"),

            html.Button("Fetch spreadsheet", id="get_gsheets", n_clicks=0),
            html.Div(id="gsheets_results"),
        ]

    @staticmethod
    def pretty_print(df):
        return [html.P(row) for (i, row) in df.iterrows()]


class RedditAPI(APIConnection):

    def connect(self, client_id, client_secret):
        """
        Connect to Reddit API.
        """

        self.api = praw.Reddit(client_id=client_id,
                               client_secret=client_secret,
                               user_agent='EDA miner')
        self.state = "authenticated"

    @cache.memoize(15*60)
    def fetch_data(self, subreddit_choice, limit):
        subreddit = self.api.subreddit(subreddit_choice)
        topics = subreddit.hot(limit=limit)

        # Parse the data and create a DataFrame
        data = [[topic.title, topic.permalink, topic.score,
                 topic.author.name, topic.selftext] for topic in topics]
        columns = ["title", "permalink", "score", "author", "text"]
        df = pd.DataFrame(data, columns=columns)

        # Infer types. Consider as sample as it will probably
        # be a small dataset
        types, subtypes = infer_types(df, is_sample=True)

        # Save the schema
        save_schema(f"{self.user_id}_schema_reddit_{subreddit_choice}",
                    types=types, subtypes=subtypes,
                    head=df.head(),
                    redis_conn=redis_conn)

        # Save the data
        redis_conn.set(f"{self.user_id}_data_reddit_{subreddit_choice}",
                       dill.dumps(df))

        # Return a preview
        return df.head()

    @property
    def login_layout(self):
        return [
            html.Div(id="reddit_login_form", children=[
                html.H5("Client id"),
                dcc.Input(id="reddit_client_id", type="text"),

                html.H5("Client secret"),
                dcc.Input(id="reddit_client_secret", type="text"),

                html.Button("Connect!", id="reddit_connect_button",
                            style={"display": "inline"}, n_clicks=0)
            ]),

            html.Div(id="reddit_UI")
        ]

    @property
    def success_layout(self):
        return [
            html.H4("Write the name of a subreddit:"),
            dcc.Input(id="reddit_subreddit", type="text", value="",),

            html.H4("How many topics to fetch?"),
            daq.NumericInput(id="reddit_ntopics", value=5),

            html.Button("Gimme dem reddits", id="get_reddit", n_clicks=0),

            html.Br(),
            html.Div(id="reddit_results"),
        ]

    @staticmethod
    def pretty_print(df):
        return [
            html.Div([
                dbc.Card([
                    dbc.CardHeader([
                        html.H4(title),
                        html.A(">> View at reddit", href=permalink),
                    ]),
                    dbc.CardBody([
                        html.H5(f"Written by {author}, "
                                f"score: {score}",
                                className='card-title'),
                        html.P(dcc.Markdown(text),
                               className="card-text"),
                    ]),
                ]),
                html.Br(),
            ]) for i, (title, permalink, score,
                       author, text) in df.iterrows()
        ]


class GAnalyticsAPI(APIConnection):

    def connect(self, client_email, private_key):
        """
        Connect to a Google Analytics account.
        """

        response = requests.post("http://127.0.0.1:5000/", json={
            "client_email": client_email,
            "user_id": self.user_id,
            "private_key": private_key
        })

        if response.status_code != 201:
            raise UnexpectedResponse("Connection to Google Analytics failed with "
                                     f"status code {response.status_code}")

        # no api to save
        self.state = "authenticated"

    @cache.memoize(5 * 60)
    def fetch_data(self, metrics):
        if not isinstance(metrics, list):
            metrics = [metrics]

        # Drop the first three characters:
        # "ga:pageviews" -> pageviews
        metrics = [metric[3:] if ":" in metric else metric
                   for metric in metrics]
        # Ask the ganalytics service to fetch the user's metrics
        response = requests.get(f"http://127.0.0.1:5000/"
                                f"{self.user_id}/{','.join(metrics)}")

        # Parse the results, create a DataFrame, and store it in Redis
        samples = []
        results = response.json()
        for metric in metrics:
            # TODO: Instead of storing each metric as its own key,
            #       they should be stored in an SQL database and
            #       being appended. Now each call not only overwrites
            #       them but older results are not kept.
            df = pd.DataFrame(results["data"][metric], columns=[metric])
            redis_conn.set(f"{self.user_id}_data_ganalytics_{metric}",
                           dill.dumps(df))

            # Take a sample, infer and save the schema
            sample = df.sample(n=50, replace=True)
            types, subtypes = infer_types(sample, is_sample=True)
            save_schema(f"{self.user_id}_schema_ganalytics_{metrics}",
                        types=types, subtypes=subtypes,
                        head=sample.head(),
                        redis_conn=redis_conn)

            samples.append(results["data"][metric][:5])

        samples = pd.DataFrame(samples, index=metrics).T
        return samples

    @property
    def login_layout(self):
        return [
            html.Div(id="ganalytics_login_form", children=[
                html.H5("Client email"),
                dcc.Input(id="ganalytics_client_email", type="text"),

                html.H5("Private key"),
                dcc.Textarea(id="ganalytics_private_key"),

                html.Button("Connect!", id="ganalytics_connect_button",
                            style={"display": "inline"}, n_clicks=0)
            ]),

            html.Div(id="ganalytics_UI"),
        ]

    @property
    def success_layout(self):
        return [
            html.Br(),
            dcc.Dropdown(id="ganalytics_metrics", placeholder="Select metrics to fetch",
                         options=[{"value": metric["id"], "label": metric["name"]}
                                  for metric in all_metrics["metrics"]],
                         multi=True),
            html.Button("Fetch metrics!", id="get_ganalytics",
                        n_clicks=0),
            html.Div(id="ganalytics_results"),
        ]

    @staticmethod
    def pretty_print(df):
        return [html.P(" -- ".join(str(x) for x in row)) for (i, row) in df.iterrows()]


class SpotifyAPI(APIConnection):

    def connect(self, client_id, client_secret):
        """
        Connect to Spotify API.
        """

        creds = util.oauth2.SpotifyClientCredentials(client_id, client_secret)
        token = creds.get_access_token()

        self.api = Spotify(auth=token)
        self.state = "authenticated"


    @property
    def login_layout(self):
        return [
            html.Div(id="spotify_login_form", children=[
                html.H5("Client id"),
                dcc.Input(id="spotify_client_id", type="text"),

                html.H5("Client secret"),
                dcc.Input(id="spotify_client_secret", type="text"),

                html.Button("Connect!", id="spotify_connect_button",
                            style={"display": "inline"}, n_clicks=0)
            ]),

            html.Div(id="spotify_UI"),
        ]

    @property
    def success_layout(self):
        return success_message("Spotify")


class QuandlAPI(APIConnection):

    # TODO: Verify if this works correctly and serves each user according
    #       to their own API key.
    def connect(self, api_key):
        """
        Connect to Quandl API.
        """

        quandl.ApiConfig.api_key = api_key

        # Not actually a handle, but can be used to get data.
        self.api = quandl.get
        self.state = "authenticated"

    @property
    def login_layout(self):
        return [
            html.Div(id="quandl_login_form", children=[
                html.H5("Quandl API key"),
                dcc.Input(id="quandl_api_key", type="text"),

                html.Button("Connect!", id="quandl_connect_button",
                            style={"display": "inline"}, n_clicks=0)
            ]),

            html.Div(id="quandl_UI"),
        ]

    @property
    def success_layout(self):
        return success_message("Quandl")
