"""
    This module will be used to graphically create models.
    RapidMiner, Weka, Orange, etc, ain't got sh!t on us :)

    You should probably not write code here.
"""

from dash.dependencies import Input, Output, State
import dash_core_components as dcc
import dash_html_components as html

import dash_cytoscape as cyto

from server import app, DEBUG
from utils import r, create_dropdown

import re
import random
from itertools import combinations
from collections import defaultdict
import plotly.graph_objs as go

from sklearn.pipeline import Pipeline, FeatureUnion
from sklearn.linear_model import LinearRegression
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.svm import SVR
from sklearn.tree import DecisionTreeRegressor
from xgboost import XGBClassifier
from sklearn.cluster import KMeans, DBSCAN
from sklearn.preprocessing import StandardScaler

stylesheet = [
    {
        'selector': 'node',
        'style': {
            'label': 'data(label)'
        }
    },
    {
        "selector": "edge",
        "style": {
            'curve-style': 'bezier',
            'target-arrow-color': 'red',
            'target-arrow-shape': 'triangle',
            'line-color': 'red'
        }
    }
]

def get_position():
    # random position in the range 180-220 for x and y
    return {'x': 200 + (0.5-random.random())*800,
    'y': 200 + (0.5-random.random())*800}

def ever_incrasing_ids():
    i = 1
    while True:
        yield i
        i += 1

        ## This probably needs work, but I leave it here for
        ## development. We need to force the user to not abuse the
        ## node system or else the browser might get overburdened
        if i > 200 and DEBUG:
            raise StopIteration

id_generator = ever_incrasing_ids()

class InputFile(LinearRegression):
    def fit(self):
        raise NotImplementedError

    def transform(self):
        raise NotImplementedError

    def predict(self):
        raise NotImplementedError

class DataCleaner(InputFile):
    pass

class DataImputater(InputFile):
    pass

class TwitterAPI(InputFile):
    pass


orders = {
    "input": 0,
    "cleaning": 1,
    "preprocessing": 2,
    "models": 3,
}

ml_options = [
    {"label": "Twitter API", "node_type": "twitter_api",
     "parent": "input", "func": TwitterAPI},
    {"label": "Input file", "node_type": "input_file",
     "parent": "input", "func": InputFile},

    # Cleaners
    {"label": "Data Cleaner", "node_type": "data_cleaner",
     "parent": "cleaning", "func": DataCleaner},
    # Preprocessors
    {"label": "Standardization", "node_type": "stdsc",
     "parent": "preprocessing", "func": StandardScaler},

    # models
    {"label": "Linear Regression", "node_type": "linr",
     "parent": "models", "func": LinearRegression},
    {"label": "Logistic Regression", "node_type": "logr",
     "parent": "models", "func": LogisticRegression},
    {"label": "K-Means Clustering", "node_type": "kmc",
     "parent": "models", "func": KMeans},
    {"label": "SVM Regression", "node_type": "svr",
     "parent": "models", "func": SVR},
    {"label": "Decision Tree Regression", "node_type": "dtr",
     "parent": "models", "func": DecisionTreeRegressor},
    {"label": "XGBoost Regression", "node_type": "xgb",
     "parent": "models", "func": XGBClassifier},
]

node_options = {options["node_type"]:options
                for options in ml_options}


class Node:
    """This class just holds data for nodes, nothing else"""
    ## TODO: Consider using slots

    def __init__(self, *, options=None, node_type=None, node_id=None):
        """
            When called with options={} it expects a dictionary
            as the ones returned by cytoscape.
        """

        if (options is None) and (node_type is None):
            raise ValueError("Provide at least one!")
        elif (options is not None) and (node_type is not None):
            raise ValueError("Provide at most one!")

        elif (node_type is not None) and (node_id is not None):
            # no options given, create a default node
            options = node_options[node_type]
            self.id = node_id
            self.func = options["func"]
            self.parent = options["parent"]

        elif options is not None:
            # if the data are nested, get only them
            options = options.get("data", options)
            self.id = options["id"]
            self.func = node_options[options["node_type"]]["func"]
            self.parent = node_options[options["node_type"]]["parent"]

        else:
            raise ValueError("Something went wrong, and we need to investigate")

        self.label = options["label"]

        self.node_type = options["node_type"]
        self.order = orders[self.parent]

        self.options = {"data": {
                            "label": self.label,
                            "node_type": self.node_type,
                            "id": self.id,
                        },
                        "position": {
                            'x': 100 + self.order*200,
                            'y': 150 + random.randint(-200, 200)
                        }}

    def render(self):
        return self.options


class NodeCollection:

    def __init__(self, nodes=[], graph=None):
        self.node_maxID = defaultdict(lambda x=0: "x_000")
        self.nodes = []
        self.graph = graph

        # If nodes are given, parse them into an internal
        # representation and increase the relevant counts
        # (nodes originally are dictionaries of attributes)
        for n in nodes:
            node = Node(options=n)
            # keep the maximum id (e.g. 'linr_002')
            self.node_maxID[node.node_type] = max(self.node_maxID[node.node_type],
                                                  node.id)
            self.nodes.append(node)

    def add_node(self, node_type):
        # Generate the ID based on previous max
        maxID = self.node_maxID[node_type]
        node_id = f"{node_type}_{int(maxID[-3:]) + 1}"

        new_node = Node(node_type=node_type, node_id=node_id)
        self.nodes.append(new_node)

    def remove_node(self, node_id):
        to_be_removed = [n for n in self.nodes if n.id == node_id]
        self.nodes.remove(to_be_removed[0])

    def render(self):
        return [node.render() for node in self.nodes]


class EdgeCollection():
    def __init__(self, edges=[], graph=None):
        self.edges = edges
        self.graph = graph

    def add_edges(self, selected):

        for combination in combinations(selected, 2):
            node1 = Node(options=combination[0])
            node2 = Node(options=combination[1])

            if node1.order == node2.order:
                continue

            elif node1.order > node2.order:
                new_edge = {"data": {
                    "source": node2.id,
                    "target": node1.id
                }}

                self.edges.append(new_edge)

            elif node1.order < node2.order:
                new_edge = {"data": {
                    "source": node1.id,
                    "target": node2.id
                }}

                self.edges.append(new_edge)

    def render(self):
        return self.edges


class Graph:

    def __init__(self, elems):
        edges = [elem for elem in elems if "source" in elem["data"]]
        nodes = [elem for elem in elems if "source" not in elem["data"]]

        self.node_collection = NodeCollection(nodes, self)
        self.edge_collection = EdgeCollection(edges, self)

    def render_graph(self):
        return self.node_collection.render() + self.edge_collection.render()


class GraphUtils:

    def __init__(self, steps):
        self.G = Graph([])
        for step in steps:
            self.G.node_collection.add_node(step[1])
        for s1, s2 in zip(self.G.node_collection.nodes[:-1],
                          self.G.node_collection.nodes[1:]):
            self.G.edge_collection.add_edges([s1.render(), s2.render()])

    def render_graph(self):
        return self.G.render_graph()



# Lauout definition for the initial setup
default_steps = [
    (0, "input_file", "Input data"),
    (1, "data_cleaner", "Data cleaning"),
    (2, "stdsc", "Standardization"),
    (3, "linr", "Linear Regression")
]

initial_graph = GraphUtils(default_steps).render_graph()


Model_Builder_Layout = html.Div([
    cyto.Cytoscape(
        id='cytoscape-graph',
        layout={'name': "preset"},
        style={"width":"90%", "height":"600px"},
        elements=initial_graph,
        stylesheet=stylesheet,
    ),

    html.Div(id="output_div", children=[

        html.Div([
            html.Button("Remove a node", id="remove_node"),
            dcc.Dropdown(options=[{"value": elem["data"]["id"],
                                   "label": elem["data"]["label"]}
                                  for elem in initial_graph[:-3]],
                         className="eight columns",
                         id="delete_options"),
        ], className="three columns", style={"display":"inline-block"}),

        html.Div([
            html.Button("Add a new node", id="add_node"),
            dcc.Dropdown(options=[{"label": option["label"],
                                   "value": option["node_type"]}
                                  for option in ml_options],
                         className="eight columns",
                         id="ml_options"),
        ], className="three columns", style={"display":"inline-block"}),

        html.Div([
            html.Button("Connect selected nodes",
                        id="connect_selected_nodes"),
        ], className="three columns", style={"display":"inline-block"}),

        html.Div([
            html.Button("Convert to model",
                        id="convert"),
            html.Div(id="model_specs"),
        ], className="three columns", style={"display":"inline-block"}),

    ], className="row"),
    html.Div(id="inspector"),
])



@app.callback(Output("cytoscape-graph", "elements"),
              [Input("remove_node", "n_clicks_timestamp"),
               Input("add_node", "n_clicks_timestamp"),
               Input("connect_selected_nodes", "n_clicks_timestamp")],
              [State("cytoscape-graph", "elements"),
               State("ml_options", "value"),
               State("delete_options", "value"),
               State("cytoscape-graph", "selectedNodeData")])
def removeNode(remove_clicked_time, added_clicked_time,
                connect_selected_time,
               elems, add_node_type, to_be_deleted, selected):

    if all(x is None for x in [remove_clicked_time, added_clicked_time,
                               connect_selected_time]):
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
        if connect_selected_time is None:
            connect_selected_time = 0

    G = Graph(elems)

    # Sort buttons based on clicked time (most recent first)
    buttons_and_clicks = sorted([
        (remove_clicked_time, "remove"),
        (added_clicked_time, "add"),
        (connect_selected_time, "connect")
    ], reverse=True)


    if buttons_and_clicks[0][1] == "remove":

        if len(elems):
            G.node_collection.remove_node(to_be_deleted)

    elif buttons_and_clicks[0][1] == "add":
        # TODO: THIS PROBABLY NEEDS A BETTER IMPLEMENTATION
        # THAN HAVING A GENERATOR IN THE GLOBAL SCOPE.
        G.node_collection.add_node(add_node_type)

    elif buttons_and_clicks[0][1] == "connect":
        if len(elems) and selected is not None:
            G.edge_collection.add_edges(selected)

    return G.render_graph()


@app.callback(Output("inspector", "children"),
              [Input("cytoscape-graph", "mouseoverNodeData")])
def inspect_node(selected):
    return [
        html.Br(),
        html.Pre(str(selected))
    ]

@app.callback(Output("delete_options", "options"),
              [Input("cytoscape-graph", "elements")])
def inspect_node(elements):
    return [{
        "value":elem["data"]["id"],
        "label": elem["data"]["label"]
        } for elem in elements if elem["data"].get("source") is None]


@app.callback(Output("model_specs", "children"),
              [Input("convert", "n_clicks")],
              [State("cytoscape-graph", "elements"),
               State("cytoscape-graph", "stylesheet")])
def convert_model(n_clicks, elements, layout):

    if n_clicks is None:
        return [html.H5("No specs defined yet")]

    else:
        pipeline_steps = []

        for g in elements:
            node_type = g["data"].get("node_type", "<UKN>")
            if node_type in node_options.keys():

                pipeline_steps.append((node_type, node_options[node_type]["func"]()))

        pipeline = Pipeline(pipeline_steps)

        return [html.P(str(pipeline))]
