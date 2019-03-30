"""
    This module will be used to show network data.

    You can write code in this module, but keep in
    mind that it may be moved later on to lower-level
    modules.
"""

from dash.dependencies import Input, Output, State
import dash_core_components as dcc
import dash_html_components as html

import dash_cytoscape as cyto

from server import app
from utils import load_df, r, create_dropdown

import random
import plotly.graph_objs as go


def get_position():
    # random position in the range 180-220 for x and y
    return {'x': 200 + (0.5-random.random())*800,
    'y': 200 + (0.5-random.random())*800}


def Network_Options(options, results):

    # TODO: Clean this by making rev_ml_options and this dictionaries
    # and then create drowdown options in another list (or with a function)
    ml_options = [
        {"label": "Input file", "value": "input_node"},
        {"label": "Linear Regression", "value": "lin_reg"},
        {"label": "Standardization", "value": "standard_scale"},
        {"label": "Data Cleaner", "value": "data_cleaner"},
        {"label": "Logistic Regression", "value": "log_reg"},
    ]

    rev_ml_options = {ml["value"]:ml["label"] for ml in ml_options}


    elements = [
        ## Parent Nodes
        {'data': {'id': 'input_nodes', 'label': 'Input file(s)'}},
        {'data': {'id': 'preprocessing', 'label': 'Data (pre-)processing'}},
        {'data': {'id': 'model', 'label': 'Model'}},

        ## Input file(s)
        {
            'data': {
                'id': 'input_node0',
                'label': 'Input file',
                'parent': 'input_nodes'
            },
            'position': {'x': 50, 'y': 150}
        },

        ## Preprocessor(s)
        {
            'data': {
                "id":"data_cleaner",
                "label": "Data Cleaner", "parent": "preprocessing",
            },
            'position': {"x":200, "y": 100},
         },
        {
            'data': {
                "id":"standard_scale",
                "label": "Standardization", "parent": "preprocessing",
            },
            'position': {"x":200, "y": 200},
         },

        ## Model(s)
        {
            'data': {
                'id': 'lin_reg0',
                'label': 'Linear Regression',
                'parent': 'model'
            },
            'position': {'x': 400, 'y': 150}
        },


        ## Edges
        {"data": {"source":"input_nodes", "target":"preprocessing"}},
        {'data': {"source":"preprocessing", "target":"model"}},
    ]


    return html.Div([
        html.H1("This is a preview, not working code."),

        cyto.Cytoscape(
            id='cytoscape-graph',
            layout={'name': "preset"},
            style={"width":"85%", "height":"500px"},
            elements=elements,
        ),

        html.Br(),
        html.Div(id="output_div", children=[



            html.Div([
                html.Button("Remove a random node", id="remove_node"),
            ], className="three columns", style={"display":"inline-block"}),




            html.Div([
                html.Button("Add a new node", id="add_node"),
                dcc.Dropdown(options=ml_options,
                             className="three columns",
                             id="ml_options"),
            ], className="three columns", style={"display":"inline-block"}),

        ], className="row"),
    ])


@app.callback(Output("cytoscape-graph", "elements"),
              [Input("remove_node", "n_clicks_timestamp"),
               Input("add_node", "n_clicks_timestamp")],
              [State("cytoscape-graph", "elements"),
               State("ml_options", "value")])
def removeNode(remove_clicked_time, added_clicked_time,
               elems, add_node_type):

    if all(x is None for x in [remove_clicked_time, added_clicked_time]):
        if elems is not None:
            return elems
        else:
            return []
    else:
        # TRY ADDING THIS: `n_clicks_timestamp='0'` DEFAULT VALUE
        # TO THE BUTTONS ABOVE TO AVOID ALL THIS TYPE CHECKING
        if remove_clicked_time is None:
            remove_clicked_time = 0
        if added_clicked_time is None:
            added_clicked_time = 0

    # Removed pressed
    if int(remove_clicked_time) > int(added_clicked_time):

        if len(elems):
            removed = random.choice(elems)
            elems.remove(removed)
        return elems

    else:

        # TODO: THIS WILL THROW AN ERROR IF A NODE IS DELETED
        # AND A NEW ONE OF THE SAME TYPE IS ADDED (due to same ID)
        # THIS REALLY NEEDS A BETTER IMPLEMENTATION. CONSIDER
        # USING SOMETHING LIKE max(elem[len(add_node_type):])
        # WHICH TAKES THE ID SUBSTING AND FINDS THE MAX, THEN
        # MAYBE ADD 1

        # count elements of the same category
        n = sum(1 if add_node_type in elem["data"]["id"] else 0
                for elem in elems)

        return elems + [{'data': {'id': add_node_type+str(n),
                                  'label': rev_ml_options[add_node_type]}}
                    ]
