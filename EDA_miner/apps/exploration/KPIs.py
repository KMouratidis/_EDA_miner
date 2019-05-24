"""
This module is about building and viewing KPIs. The user should be \
able to view more advanced graphs and also create their own indicators.

Global Variables:
    - Sidebar: To be used for creating side-menus.

Functions:
    - KPI_Options: Generate the layout of the dashboard.

Dash callbacks:
    - render_variable_choices_kpi: Create a menu of dcc components for \
                                   the user to choose  plotting options.
    - plot_graph_kpi: Plot the graph according to user choices.

Notes to others:
    Contributions are greatly needed and encouraged here. Main \
    functionality is still lacking in this part. You can use this \
    module to add new buttons, input, or other interface-related, \
    element, or maybe a new type of graph (in which case implement \
    it in `graphs.kpis.py`). Working on exporting KPI graphs is \
    also encouraged.
"""


from dash.dependencies import Input, Output, State
import dash_core_components as dcc
import dash_html_components as html
from dash.exceptions import PreventUpdate

import dash_daq as daq
import dash_bootstrap_components as dbc

from server import app
import layouts
from utils import create_dropdown, get_data
from apps.exploration.graphs import kpis
################## Private start ##################
from flask_login import current_user
################## Private end ##################

import pandas as pd
from datetime import timedelta, datetime


Sidebar = [
        ################## Private start ##################
        html.H4('Key Performance Indicators', id='kpis'),
        html.Ul([
            html.Button('Built Your KPIs'),
            html.Button('Baseline Modeling'),
        ], style={"display": "inline"}),

        html.Div(id="SideBar-kpis"),
        ################## Private end ##################
    ]

graph_types = {
    "Baseline": "baseline",
    "Value Centers": "value_centers"
}


def KPI_Options(options, results):

    return html.Div(children=[

        html.Div(create_dropdown("Available datasets", options,
                                 multi=False, id="dataset_choice_kpi"),
                 className="horizontal_dropdowns"),

        # TODO: use this for kpi/graph selection ?
        html.Div(create_dropdown("Select graph type", options=[
            {"label": k, "value": v} for k,v in graph_types.items()
        ], id="graph_choice_kpi"), className="horizontal_dropdowns"),

        html.Div(id="menu_and_contents"),

    ])


@app.callback(Output("menu_and_contents", "children"),
              [Input("graph_choice_kpi", "value"),
               Input("dataset_choice_kpi", "value")],
              [State("user_id", "children")])
def render_menu_kpi(graph_choice, dataset_choice, user_id):
    """
    Create a menu of dcc components for the user to choose \
    plotting options.

    Args:
        graph_choice (str): Type of graph.
        dataset_choice (str): Name of dataset.
        user_id (str): Session/user id.

    Returns:
        list(list(dict)): Key-value pairs to be input as \
                          `dcc.Dropdown` options.

    Notes on implementation:
        Currently only one type of KPI graph is supported, but more \
        should be added later on. Additionally, work should be done \
        on building custom KPIs and maybe graphs.
    """

    ################## Private start ##################
    if user_id == "<registered_user>":
        # if the user is a registered user, override their
        # name for use within this function
        user_id = current_user.username
    ################## Private end ##################

    df = get_data(dataset_choice, user_id)

    # Make sure all variables have a value before returning choices
    if any(x is None for x in [df, dataset_choice]):
        return []

    options = [{'label': col[:35], 'value': col} for col in df.columns]

    if graph_choice == "baseline":
        return [
            html.Div(id="variable_choices_kpi", children=[

                html.Div(create_dropdown("X variables", options=options,
                                         multi=False, id="xvars_kpi"),
                         className="horizontal_dropdowns", style={"width": "23%"}),

                html.Div(create_dropdown("Y variable", options=options,
                                         multi=True, id="yvars_kpi"),
                         className="horizontal_dropdowns", style={"width": "23%"}),
                html.Div(create_dropdown("Bar Chart variable", options=options,
                                         multi=False, id="secondary_yvars_kpi"),
                         className="horizontal_dropdowns", style={"width": "23%"}),

                # TODO: Break this in two chained date pickers
                html.Div([
                    html.H5("Select dates:"),
                    dcc.DatePickerRange(id="my-date-picker-range")
                ], className="horizontal_dropdowns", style={"width": "23%"}),

            ]),

            dcc.Graph(id="graph_kpi_baseline"),
        ]

    elif graph_choice == "value_centers":
        return [
            html.H4("Value centers. Not implemented yet."),
            dcc.Graph(id="graph_kpi_value_centers"),
        ]

    else:
        raise PreventUpdate()


def get_dates(xvars=None, df=None):
    if (xvars is not None) and (df is not None):
        return pd.to_datetime(df[xvars])
    else:
        return [datetime.today(), datetime.today(), datetime.today()]


@app.callback([Output("my-date-picker-range", "min_date_allowed"),
               Output("my-date-picker-range", "max_date_allowed"),
               Output("my-date-picker-range", "initial_visible_month")],
              [Input("xvars_kpi", "value")],
              [State("dataset_choice_kpi", "value"),
               State("user_id", "children")])
def render_variable_choices_kpi(xvars, dataset_choice, user_id):

    ################## Private start ##################
    if user_id == "<registered_user>":
        # if the user is a registered user, override their
        # name for use within this function
        user_id = current_user.username
    ################## Private end ##################

    df = get_data(dataset_choice, user_id)
    dates = get_dates(xvars, df)

    # slice notation works on both lists and pandas
    return [dates[:1], dates[-1:], dates[:1]]



@app.callback(
    Output("graph_kpi_baseline", "figure"),
    [Input("xvars_kpi", "value"),
     Input("yvars_kpi", "value"),
     Input("secondary_yvars_kpi", "value"),
     Input("my-date-picker-range", "start_date"),
     Input("my-date-picker-range", "end_date")],
    [State("user_id", "children"),
     State('dataset_choice_kpi', 'value')])
def plot_graph_baseline(xvars, yvars, secondary_yvars, start_date, end_date,
                   user_id, dataset_choice):
    """
    Plot the graph according to user choices.

    Args:
        xvars (str): `x-axis` of the graph.
        yvars (str or list(str)): `y-axis`, can be multiple.
        secondary_yvars: `bar-chart` variable.
        user_id (str): Session/user id.
        dataset_choice (str): Name of dataset.

    Returns:
        dict: A dictionary holding a plotly figure including layout.
    """

    ################## Private start ##################
    if user_id == "<registered_user>":
        # if the user is a registered user, override their
        # name for use within this function
        user_id = current_user.username
    ################## Private end ##################

    df = get_data(dataset_choice, user_id)
    dates = get_dates(xvars, df)

    if any(x is None for x in [xvars, yvars, secondary_yvars,
                               df, dataset_choice]):
        return {}

    # if both are provided
    if start_date and end_date:
        df = df[(dates >= start_date) & (dates <= end_date)]

    # TODO: handle the case where we don't have enough months
    # baseline graph
    traces = kpis.baseline_graph(df, xvars, yvars, secondary_yvars)

    return {
        'data': traces,
        'layout': layouts.default_2d(xvars, yvars[0])
    }
