"""
This module provides utilities, functions, and other code that is \
meant to be used across the app. This may undergo changes soon.

Functions:
    - cleanup: Clean up after the Dash app exits.
    - create_dropdown: Create a dropdown with a title.
    - create_table: Creates a `dash_table.DataTable` given a `pd.DataFrame`.
    - encode_image: Read and base64-encode an image for the dash app.
    - get_data: Get a `pandas.DataFrame` with the specified data.
    - hard_cast_to_float: Convert to float or return 0.
    - parse_contents: Decode uploaded files and store them in Redis.
    - pretty_print_tweets: Create H5 elements from the user's Twitter \
                           timeline.
    - redis_startup: Connect to a Redis server & handle startup.

Global variables:
    - r: A Redis connection that is used throughout the app.
    - mapping: A dict that maps tags to sklearn models meant for \
               creating dropdowns and used in `apps.analyze` modules.

Notes to others:
    You should probably not write code here, unless you are adding \
    functions aimed at being used by many lower-level modules. \
    Some of the functions here will later be moved to lower-level \
    modules (e.g. `pretty_print_tweets`).
"""

import dash_html_components as html
import dash_core_components as dcc
import dash_table

import visdcc

from data.data_utils.schema_heuristics import infer_types

from flask_login import current_user
from itertools import chain
import pandas as pd
import numpy as np
import dill
import feather
import base64
import json
import io
import redis
import pickle
import os
import tempfile


# TODO: Implement user_id correctly:
# create a Redis entry with all `user_id`s that
# joined the session and cleanup for each of them
# TODO: Persist data from logged in users
def cleanup(redis_conn):
    """
    Clean up after the Dash app exits.

    Args:
        redis_conn: `redis.Redis` object.

    Further details:
        Flush every key stored in the Redis database. If there \
        are users that have logged in and uploaded data, store \
        those on disk. Also remove any static files generated \
        while the server was running.
    """

    ################## Private start ##################
    # Get all keys and their data in a dict and save as json
    redis_data = {k.decode(): redis_conn.get(k)
                  for k in redis_conn.keys('*')
                  if not k.decode().startswith("python_generated_ssid_")}
    with open("redisData.pkl", "wb") as f:
        pickle.dump(redis_data, f)
    ################## Private end ##################
    print("Cleaning up...")
    redis_conn.flushdb()

    # Remove user images
    static_path = os.path.dirname(__file__) + "/static/images"
    for img in os.listdir(static_path):
        if img.startswith("python_generated_ssid"):
            os.remove(f"{static_path}/{img}")


def create_dropdown(name, options, **kwargs):
    """
    Create a dropdown with a title.

    Args:
        name (str): the title above the dropdown.
        options (list(dict)): dictionaries should contain keys at least \
                             the keys (label, value).
        **kwargs: keyword-value pairs. Accepts any keyword-arguments \
                  that can be passed to `dcc.Dropdown`.

    Returns:
        list: an H5 and the Dropdown.
    """

    return [
        html.H6(name+":"),
        dcc.Dropdown(
            options=options,
            **kwargs
        )]


def create_table(df, table_id="table", columns=None):
    """
    Creates a `dash_table.DataTable` given a `pandas.DataFrame`.

    Args:
        df (`pandas.DataFrame`): the data.
        table_id (str, optional): id of the table element for usage \
                                  with dash callbacks.
        columns (list(dict)): the column data passed to the data table.

    Returns:
        A `dash_table.DataTable` with pagination.
    """

    if columns is None:
        columns = [{"name": i, "id": i} for i in df.columns]

    return html.Div([
        dash_table.DataTable(
            id=table_id,
            columns=columns,
            data=df.to_dict("rows"),
            style_table={
                'maxHeight': '450px',
            },
            sort_action="native",
            sort_mode='multi',
            editable=True,
            filter_action="native",
            page_action='native',
            page_current=0,
            page_size=10,
            # n_fixed_rows=1,
            style_cell={
                'minWidth': '100px',
                # 'maxWidth': '500px',
                # 'overflow': 'hidden',
                # 'textOverflow': 'ellipsis',
                'paddingLeft': '15px',
                "textAlign": "left",
                # 'paddingRight': '15px',
            },
            style_data_conditional=[
                {
                    'if': {'row_index': 'odd'},
                    'backgroundColor': 'rgb(218, 218, 218)'
                },
                {
                    'if': {'row_index': 'even'},
                    'backgroundColor': 'rgb(248, 248, 248)'
                },
            ],
            style_header={
                'backgroundColor': 'rgb(30, 30, 30)',
                'color': 'rgb(230,230,230)',
                "fontWeight": "bold",
                "textAlign": "left",
                "paddingLeft": "5px"
            },
        )
    ], style={
        "overflowX": "auto",
        "overflowY": "hidden",
    })


def encode_image(image_path):
    """
    Read and base64-encode an image for the dash app.

    Args:
        image_path (str): absolute path or relative to the \
                          top-level directory.

    Returns:
        A str to be used for the src attribute of an img element.
    """

    return 'data:image/png;base64,{}'.format(base64.b64encode(
        open(image_path, 'rb').read()).decode())


# # TODO: use a more unified interface
# def get_data(api_choice, user_id):
#     """
#     Get a `pandas.DataFrame` with the specified data.
#
#     Args:
#         api_choice (str): the key used by the Redis server \
#                           to store the data.
#         user_id (str): the user for whom to fetch data.
#     """
#
#     # api_choice already contains the user (?)
#     # e.g.: admin_user_data_iris
#
#     if api_choice == "gsheets_api":
#         df = pickle.loads(r.get(f"{user_id}_{api_choice}_data"))
#
#     # uploaded data
#     elif any(x in api_choice for x in ["user_data", "quandl_api",
#                                        "example_data"]):
#         df = pickle.loads(r.get(api_choice))
#
#     else:
#         df = None
#
#     return df

# TODO: This might need to get moved to a higher module
def get_dataset_options(redis_conn):
    """
    Get datasets available to user as options for `dcc.Dropdown`.

    Args:
        redis_conn (`redis.Redis`): Connection to a Redis database.

    Returns:
        list(dict): A list of options to be used for making \
                    dropdowns for variables.
    """

    user_id = current_user.username

    # Get all available datasets
    dataset_keys = redis_conn.keys(f"{user_id}_data_*")
    # Also get the example datasets
    example_dataset_keys = redis_conn.keys(f"example_data_*")

    # Join the two and decode them
    dataset_keys = [key.decode() for key in chain(dataset_keys,
                                                  example_dataset_keys)]

    available_datasets = [
        {'label': k, 'value': k}
        for k in dataset_keys
    ]

    # TODO: Review if this is really needed.
    # This will never happen since we have the example datasets.
    if len(available_datasets) < 1:
        available_datasets = [{'label': "No uploaded data yet",
                               'value': "no_data"}]

    return available_datasets


def get_data_schema(dataset_key, redisConn):
    """
    Get a dict with the specified data's schema. The schema contains \
    three keys: types (int, float, ...), subtypes (binary, email, ...), \
    and head (5 rows from the `pd.DataFrame` sample).

    Args:
        dataset_key (str): the key used by the Redis server \
                           to store the data.
        redisConn (`redis.Redis`): Connection to a Redis database.
    """

    schema_key = dataset_key.replace("_data_", "_schema_")

    schema = redisConn.get(schema_key)
    if schema is not None:
        schema = dill.loads(schema)

    return schema


def hard_cast_to_float(x):
    """
    Convert to float or return 0.

    Args:
        x (anything): will be type-casted or 0'ed.

    Returns:
        float.
    """

    try:
        ret = np.float32(x)
    except ValueError:
        ret = 0.

    return ret


def interactive_menu(outputElem):
    """
    Create the necessary elements for the sidemenus to become interactive.

    Args:
        outputElem (str): The id for the div with the contents \
                          of the sidemenu.

    Returns:
        list: Dash elements, the sidebar, its buttons, and the \
              JS script to be run.
    """

    return [
        # The second sidebar with the tab-specific menu
        html.Div(id="sidenav2", className="sidenav2", children=[
            # Close button for the sidebar
            html.A(html.I(className="fas fa-times"), className="closebtn2",
                   id="closebtn2"),

            # Contents of the sidebar
            html.Div(id=outputElem),
        ]),

        # Open button for the sidebar
        html.Span(id="open_menu2", className="open_menu2", children=[
            html.I(className="fas fa-angle-double-right"),
        ]),

        # Interactivity: opening/closing the sidebar resizes
        # the main div and hides/shows appropriate menu buttons
        visdcc.Run_js(id='close_sidebar', run="""
            // open the navigation bar
            openNav()
    
            // show the button for opening the submenu
            var elem = document.getElementById("open_menu2");
            elem.style.display = "inline-block";
            // and bind the appropriate function to it
            elem.onclick = function(){openNav2()};
    
            // do the same for the close button
            var elem2 = document.getElementById("closebtn2");
            elem2.onclick = function(){closeNav2()};
        """)
    ]


def save_schema(key, types, subtypes, head, redisConn):
    """
    Save the schema including a preview for the data.

    Args:
        key (str): The Redis key where to save the data.
        types (dict): Mapping of columns to data types.
        subtypes (dict): Mapping of columns to secondary data types.
        head (`pd.DataFrame`): The first 5 rows of the data.

    Returns:
        bool: Whether Redis successfully stored the key.

    TODO: This can probably be dumped to a regular SQL database
          or a document storage database (i.e. MongoDB).
    """

    if not isinstance(head, pd.DataFrame):
        raise ValueError("Incorrect data type for 'head'.")

    if len(head) > 5:
        head = head[:5]

    ret = redisConn.set(key, dill.dumps({
        "types": types,
        "subtypes": subtypes,
        "head": head
    }))

    return ret


# TODO: this function needs to be reviewed because
#       it doesn't work correctly on error (i.e. returns a Div).
def parse_contents(contents, filename, date, user_id, redisConn):
    """
    Decode uploaded files and store them in Redis.

    Args:
        contents (str): The content of the file to be decoded.
        filename (str): Name of uploaded file.
        date (str): (modification?) date of the file.
        user_id (str): The user for whom to fetch data.
        redisConn (`redis.Redis`): The connection to the desired database.

    Further details:
        After decoding the uploaded file, handle any remaining \
        operations here. This was stolen from the dash docs. Currently \
        it only supports csv, xls(x), json, and feather file types.
    """

    content_type, content_string = contents.split(',')
    decoded = base64.b64decode(content_string)

    name, extension = os.path.splitext(filename)

    try:
        if extension == "csv":
            # Assume that the user uploaded a CSV file
            df = pd.read_csv(
                io.StringIO(decoded.decode('utf-8')))

        elif "xls" in extension:
            # Assume that the user uploaded an excel file
            df = pd.read_excel(io.BytesIO(decoded))

        elif extension == "json":
            # Assume that the user uploaded a json file
            try:
                df = pd.DataFrame.from_dict(json.loads(decoded.decode('utf-8')))
            except ValueError:
                # JSON file is probably only one row, so convert it to list
                df = pd.DataFrame.from_dict([json.loads(decoded.decode('utf-8'))])

        elif extension == "feather":
            # Assume that the user uploaded a feather file
            # Since this only reads from a file, we create
            # a temporary file
            with tempfile.NamedTemporaryFile() as tmp:
                tmp.write(decoded)
                # Pandas read_feather doesn't seem to work
                df = feather.read_dataframe(tmp.name)

        else:
            return html.Div(['Format not yet supported.'])

    except Exception as e:
        print(e)
        return html.Div(['There was an error processing this file.'])

    # Store to redis.
    # IMPORTANT: Follow this key naming schema:
    # {user_id}_{data|apihandle|schema}_{source}_{name}
    redisConn.set(f"{user_id}_data_userdata_{name}", pickle.dumps(df))

    # Take a sample and infer the schema from that
    sample = df.sample(n=50, replace=True).dropna()
    types, subtypes = infer_types(sample, is_sample=True)

    # Save the inferred schema to Redis
    save_schema(key=f"{user_id}_data_userdata_{name}",
                types=types, subtypes=subtypes,
                head=sample.head(),
                redisConn=redisConn)

    return html.Div([
        "Data uploaded successfully."
    ])


def redis_startup():
    """
    Connect to a Redis server & handle startup.

    Returns:
        `redis.Redis`: a connection to a Redis server.

    Further details:
        Connects to a Redis server on its default port (6379) and \
        is also responsible for any other startup operations needed.
    """

    redis_conn = redis.Redis(host="localhost", port=6379, db=0)
    ################## Private start ##################
    if os.path.exists("redisData.pkl"):
        with open("redisData.pkl", "rb") as f:
            redis_data = pickle.load(f)

        # The pickle is a dictionary with key-value pairs taken
        # out of Redis, some of those are api handles (connection
        # objects from python libraries)
        for k, v in redis_data.items():
            redis_conn.set(k, v)
    ################## Private end ##################

    # Load some example data for all users
    for file in os.listdir("../example_data"):
        if file.endswith("csv"):
            name = file[:-4]

            df = pd.read_csv("../example_data/" + file)
            redis_conn.set(f"example_data_{name}",
                           dill.dumps(df))

            # Get a sample from this dataframe, infer types, and save them
            sample = df.sample(50, replace=True)
            types, subtypes = infer_types(sample, is_sample=True)

            save_schema(key=f"example_schema_{name}",
                        types=types, subtypes=subtypes,
                        head=sample.head(),
                        redisConn=redis_conn)

    return redis_conn


r = redis_startup()
