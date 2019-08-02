
from dash.dependencies import Input, Output, State
import dash_core_components as dcc
import dash_html_components as html

from .app_data import app
from .upload import Upload_Options
from .data_view import View_Options
from .apis import API_Options
from .schemata import Schema_Options

################## Private start ##################
from flask_login import current_user
################## Private end ##################


app.layout = html.Div(children=[
    html.Div("admin_man", id="user_id"),

    html.Div(children=[
        dcc.Tabs(id="level2_tabs", value='upload_data', children=[
            dcc.Tab(label='Upload Data', value='upload_data',
                    id="upload_data"),
            dcc.Tab(label='Connect to API', value='api_data',
                    id="api_data"),
            dcc.Tab(label='View Data', value='view_data',
                    id="view_data"),
            dcc.Tab(label="Edit data schema", value="edit_schema",
                    id="edit_schema")
        ]),

        html.Div(id="data-content"),
    ]),
])


@app.callback(Output('data-content', 'children'),
              [Input('level2_tabs', 'value')],
              [State("user_id", "children")])
def tab_subpages(tab, user_id):
    """
    Given the low-level tab choice, render the appropriate view.

    Args:
        tab (str): the low-level tab.
        user_id (str): the user/session uid.

    Returns:
        A list of HTML-dash components, usually within a div.
    """

    ################## Private start ##################
    if user_id == "<registered_user>":
        # if the user is a registered user, override their
        # name for use within this function
        user_id = current_user.username
    ################## Private end ##################

    if tab == 'upload_data':
        # TODO: This might need change, depending on whether we specify
        #       different privileges for logged-in users.
        return Upload_Options

    elif tab == "view_data":
        return View_Options(user_id)

    elif tab == "api_data":
        # TODO: This might need change when the login is implemented
        return API_Options

    elif tab == "edit_schema":
        return Schema_Options(user_id)