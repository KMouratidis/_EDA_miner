"""
    This module will be used to show and export reports.

    You can write code in this module, but keep in
    mind that it may be moved later on to lower-level
    modules.

"""

from dash.dependencies import Input, Output, State
import dash_core_components as dcc
import dash_html_components as html

import dash_table
from server import app
from utils import load_df, r, create_dropdown
from apps.data_tabs.View import get_data
from apps.exploration_tabs.graph_functions import graphs2d

import numpy as np
import pandas as pd
import plotly.graph_objs as go


#Only works for the Deployment server (aka we have to pay).
def print_button():
    printButton = html.Button(['Print PDF'],className="button no-print print")
    return printButton


#df = get_data(dataset_choice, user_id)

def Reports_Options(options, results):

   return html.Div(children=[

         # Choose a dataset
         html.Div(create_dropdown("Available datasets", options,
                                    multi=False, id="dataset_choice_report"),
                  style={'width': '47.5%',
                           'display': 'inline-block',
                           'margin':"10px"}
         ),

         # Choose a report
         html.Div(create_dropdown("Choose Report type",
                  options = [
                     {'label': 'Marketing Report', 'value': 'marketing'},
                     {'label': 'Financial Report', 'value': 'finance'},
                     {'label': 'Customer Relationship Report', 'value': 'crm'},
                     {'label': 'Social Media Report', 'value': 'social'}
                  ], multi=False, id="report_choice"),
                     style={'width': '47.5%',
                              'display': 'inline-block',
                              'margin':"10px"}
         ),
         # Here should be a print button, see above for more details
         html.Button(print_button()),
         # Here should be the actual report in a whole new div, since it will contain four graphs and some texts
         html.Div(id = 'report')
      ])

@app.callback(Output("report", "children"),
              [Input("dataset_choice_report", "value"),
               Input("report_choice", "value")],
              [State("user_id", "children")])
def render_report_choice(dataset_choice, report_choice, user_id):
   df = get_data(dataset_choice, user_id)

    # Make sure all variables have a value before returning choices
   if any(x is None for x in [df, dataset_choice, report_choice]):
      return [html.H4("Select both dataset and a report type.")]