"""
    This module will be used to plot 3D graphs.

    You can write code in this module, but keep in
    mind that it may be moved later on to lower-level
    modules. Also, there is a chance that this will be
    moved entirely into another tab.
"""

from dash.dependencies import Input, Output, State
import dash_core_components as dcc
import dash_html_components as html

from server import app
from utils import load_df, r, create_dropdown

import plotly.graph_objs as go
import peakutils

def Exploration3D_Options(options, results):


    return html.Div(children=[
        html.Button("mpl3d or mpld3 ??!!", id="d33d"),

        html.H4("Not implemented yet"),

        dcc.Graph(id="graph"),
    ])
