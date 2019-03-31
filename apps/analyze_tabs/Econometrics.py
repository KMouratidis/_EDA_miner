"""
    To be implemented.
"""

from dash.dependencies import Input, Output, State
import dash_core_components as dcc
import dash_html_components as html

from server import app
from utils import load_df, r, create_dropdown
from apps.data_tabs.View import get_data


def Econometrics_Layout(options, results):

    return html.Div([html.H4("Nothing to see here, move on.")])
