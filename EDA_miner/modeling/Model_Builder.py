"""
This module will be used to graphically create models. \
RapidMiner, Weka, Orange, etc, ain't got sh!t on us :)

You should probably not write code here, UNLESS you know \
what you're doing.

Dash callbacks:
    - update_radio_buttons_modify_params: List the available options for \
                                          the selected node and parameter.
    - modify_graph: Handle everything about the model builder.
    - render_deletion_menu: Update the dropdown that lists the nodes \
                            available for deletion.
    - add_node_menu_toggle: Show/hide the menu for adding new nodes.

"""

from dash.dependencies import Input, Output, State
import dash_core_components as dcc
import dash_html_components as html
from dash.exceptions import PreventUpdate

import dash_cytoscape as cyto
from inspect import getfullargspec

from .server import app, redis_conn
from utils import create_dropdown, get_data_schema, get_dataset_options
from .styles import cyto_stylesheet
from .models import pipeline_creator, pipeline_classes
from .models.graph_structures import Graph, GraphUtils, orders
from .models.graph_structures import node_options, ml_options
from .models.graph_structures import prebuilt_pipelines

import dill
from flask_login import current_user


SideBar_modelBuilder = []

add_node_options = [
    {"label": model['label'], "value": model['node_type']}
    for model in ml_options
]

# Layout definition for the initial setup
default_steps = prebuilt_pipelines["default"]
initial_graph = GraphUtils(default_steps).render_graph()

Model_Builder_Layout = html.Div([

    html.Div([

        # The left side with the options
        html.Div(id="model_choices", children=[

            # Add a node
            html.Div([
                # We need a button because the user might want to
                # add multiple nodes of the same type, and it also
                # makes sense for most cases, I guess
                html.Button("Add a node.", id="add_nodes"),
                dcc.Dropdown(options=add_node_options, multi=False,
                             id="add_new_node_type")
            ]),

            # Remove node
            html.Div([
                # We need to update the delete options when nodes
                # are added or deleted, and since it cannot be both
                # Input and Output we need the button as an middle step
                html.Button("Remove node.", id="remove_nodes"),
                dcc.Dropdown(multi=False, id="remove_old_node")
            ]),

            # Update a node / modify params
            html.Div([

                html.Button("update node parameters.", id="update_nodes"),

                *create_dropdown("Node options", options=[], multi=False,
                                 id="update_parameters", clearable=False),

                dcc.RadioItems(id="update_parameter_values",
                               labelStyle={
                                   'display': 'inline-block',
                                   'margin': '5px'
                               }),
            ]),

            # Choose prebuilt pipeline
            html.Div([
                html.Button("Load prebuilt pipeline.", id="prebuilt_nodes"),
                dcc.Dropdown(multi=False, id="prebuilt_models_dropdown",
                             options=[
                                 {"value": k, "label": k}
                                 for (k, v) in prebuilt_pipelines.items()
                             ])
            ]),

            # Connect selected nodes
            html.Div([html.Button("Connect selected nodes.",
                                  id="connect_nodes")]),

            #
            html.Div([
            ], id="node_options"),

        ], className="col-sm-3"),


        # The network graph
        html.Div([
            cyto.Cytoscape(
                id='cytoscape-graph',
                layout={'name': "preset"},
                style={"height": "600px"},
                elements=initial_graph,
                stylesheet=cyto_stylesheet,
            )
        ], className="col-sm-9"),

    ], className="row"),


    # A hidden div to get the outputs of all the graph operations.
    # Mainly used as a convenience for separating callbacks.
    html.Div([

        html.Div(id="add_div"),
        html.Div(id="remove_div"),
        html.Div(id="update_div"),
        html.Div(id="prebuilt_div"),
        html.Div(id="connect_div"),

    ], id="hidden_div", style={"display": "none"}),

])


# Get the signatures from the generic Graph class
for action, func in zip(["add", "remove", "update", "prebuilt", "connect"],
                        [Graph.add, Graph.remove, Graph.update,
                         Graph.prebuilt, Graph.connect]):

    extra_state = []
    if action == "update":
        extra_state.append(State("cytoscape-graph", "tapNodeData"))
    elif extra_state == "connect":
        extra_state.append(State("cytoscape-graph", "selectedNodeData"))

    @app.callback(Output(f"{action}_div", "children"),
                  [Input(f"{action}_nodes", "n_clicks")],
                  [State(f"{action}_{param}", "value")
                   for param in getfullargspec(func).args[1:]]+extra_state)
    def update_nodes(n_clicks, *values):
        user_id = current_user.username

        # Get the current model
        curr_model = dill.loads(redis_conn.get(f"{user_id}_pipelines_current"))
        # Update it
        if action == "update":
            curr_model.connect(selected=values)
        else:
            curr_model.dispatch(action, *values)
        # Save the modified model
        redis_conn.get(f"{user_id}_pipelines_current", dill.dumps(curr_model))

        # Dummy return
        return n_clicks


# We get the divs as input just we need to trigger an update via
# callback. The graph is actually rendered in python and after
# each independent action. Also, the remove nodes dropdown is a
# special case. Since we can only remove nodes that exist in the
# graph, it needs to be updated as soon as the graph is update.
@app.callback([Output("cytoscape-graph", "elements"),
               Output("remove_node_dropdown", "options")],
              [Input(f"{action}_div", "n_clicks")
               for action in ["add", "remove", "update",
                              "prebuilt", "connect"]])
def update_nodes(*_):
    user_id = current_user.username

    # Get the current model
    curr_model = redis_conn.get(f"{user_id}_pipelines_current")
    # Get the current nodes as options for the remove_node_dropdown
    removal_options = curr_model.available_nodes_for_removal()

    return curr_model.render(), removal_options


# Show the available parameter options for the selected node type / model
@app.callback(Output("update_parameters", "options"),
              [Input("cytoscape-graph", "tapNodeData")])
def show_configurable_parameters(tap_node):
    # e.g. lin_reg003 -> lin_reg
    model_type = tap_node["id"][:-3]

    model_class = node_options[model_type]["model_class"]
    parameters = list(model_class.modifiable_params.keys())

    return [
        {"label": arg, "value": arg}
        for arg in parameters
    ]


# According to the choice of parameter, render the choices for its values
@app.callback(Output("update_parameter_values", "options"),
              [Input("update_parameters", "value")],
              [State("cytoscape-graph", "tapNodeData")])
def show_parameter_values(parameter, tap_node):

    model_type = tap_node["id"][:-3]
    model_class = node_options[model_type]["model_class"]

    return [
        {"label": str(val), "value": val}
        for val in model_class.modifiable_params[parameter]
    ]


#
# ================ OLD ================
#

# Callback for SYMPY 1
@app.callback(Output("data_holder", "children"),
              [Input("modify_option_dropdown", "value")],
              [State("modify_option_dropdown", "options")])
def button_adder(selected, options):

    if selected is None:
        return [
            html.Br(),
            html.Br(),

            *debugger_layout,
        ]

    # Looping over all the options enforces (hopefully the correct) order
    selected_columns = {col["value"]: col["value"] for col in options
                        if col["value"] in selected}
    all_columns = {col["value"]: col for col in options}

    return [
        html.Br(),
        html.Br(),

        html.Table(
            # Header
            [html.Tr([html.Th(col) for col in ['Column name',
                                               'Assigned symbol']])] +
            # Body
            [html.Tr([
                html.Td(col),
                html.Td(col),
            ]) for col in selected]
        ),

        dcc.Textarea(id="text_input"),

        dcc.Store(id="mapping_store", data={"selected_columns": selected_columns,
                                            "all_columns": all_columns})
    ]




# def modify_graph(remove_clicked_time, connect_selected_time,
#                  modify_node_time, load_prebuilt_time, *add_nodes):
#
#     if buttons_and_clicks[0][1] == "modify":
#         if tapped is not None:
#             for node in G.node_collection.nodes:
#                 # iterate over all the nodes to find the appropriate one
#                 # TODO: The fact that is is necessary means that `Graph`
#                 #       should implement a __get__ method (or w/e it is)
#                 if node.id == tapped["id"]:
#
#                     if node.node_type == "feat_maker":
#
#                         try:
#                             dataset_choice = pipeline_creator.find_input_node(
#                                 elems).dataset
#                         except AttributeError:
#                             raise PreventUpdate()
#
#                         # Get the mapping symbols
#                         # These are the same now but will be changed later
#                         user_columns = list(mapping_store["selected_columns"])
#                         user_symbols = list(mapping_store["selected_columns"].values())
#
#                         # left- and right-hand side
#                         lhs = ','.join(user_symbols)
#                         rhs = ' '.join(user_symbols)
#
#                         # TODO: Make sure that these symbols are defined in the
#                         #       correct order and that this order is preserved
#                         #       when passed to the func inside the pipeline.
#                         #       Line 183 probably fixes this but we need to
#                         #       double check.
#                         exec_commands = [
#                             f"{lhs} = sympy.symbols('{rhs}')",
#                             f"f = {user_text}",
#                             f"lambdify( ({lhs}), f)",
#                         ]
#
#                         func_name = f"{user_id}_feat_{'-'.join(user_columns)}"
#                         # Store the func to Redis, and save only the
#                         # key. This is due to python functions not
#                         # being JSON serializable.
#                         redis_conn.set(func_name, dill.dumps(exec_commands))
#
#                         # TODO: This needs improvement, e.g. with adding
#                         #       variables in the edges and passing data
#                         #       through there. The current implementation
#                         #       is forced to load the dataset twice.
#                         params = {"func_name": func_name,
#                                   "cols": user_columns,
#                                   "dataset_choice": dataset_choice,
#                                   "user_id": user_id}
#                         node.options["data"]["func_params"].update(params)
#
#                     else:
#                         node.options["data"]["func_params"].update({
#                             modify_node_attribute: modify_node_params
#                         })
#
#     return G.render_graph()





@app.callback(Output("other_menus", "children"),
              [Input("modify_option_dropdown", "value")],
              [State("cytoscape-graph", "tapNodeData")])
def update_radio_buttons_modify_params(value, selected):
    """
    List the available options for the selected node and parameter.

    Args:
        value (str): The parameter to be modified.
        selected (dict): The node selected by the user.

    Returns:
        A `dcc.RadioItems` element with the available choices for the \
        selected parameter.
    """

    if selected is None or value is None:
        return [html.H4("Nothing selected.")]

    if len(selected):
        # func is a sklearn-like class
        func = node_options[selected["node_type"]]["func"]

        # If the node is an input node, get the available datasets
        if isinstance(func(), pipeline_classes.GenericInput):

            # if isinstance(func(), pipeline_classes.TwitterAPI):
            #     twitter_data = r.keys(f"{user_id}_data_twitter*")
            #     choices = [{"label": k.decode(), "value": k.decode()}
            #                for k in twitter_data]
            # else:
            choices = get_dataset_options(redis_conn)

        elif isinstance(func(), pipeline_classes.FeatureMaker):
            return [
                html.Div(id="data_holder"),
                html.Div(id="sympy_output"),
            ]

        else:
            choices = [
                {"label": str(val), "value": val}
                for val in func.modifiable_params[value]
            ]

    return [
    ]


@app.callback(Output("delete_options", "options"),
              [Input("cytoscape-graph", "elements")])
def render_deletion_menu(elements):
    """
    Update the dropdown that lists the nodes available for deletion.

    Args:
        elements (list(dict)): The cytoscape elements.

    Returns:
        list(dict): Options for the `delete_options` dropdown.
    """

    return [{
        "value": elem["data"]["id"],
        "label": elem["data"]["label"]
        } for elem in elements if (elem["data"].get("source") is None) and
                                  ("parent" in elem["data"])]


@app.callback([Output("modal", "is_open"),
               Output("model_specs", "children")],
              [Input("convert", "n_clicks"),
               Input("close", "n_clicks")],
              [State("cytoscape-graph", "elements"),
               State("cytoscape-graph", "stylesheet"),
               State("modal", "is_open")])
def convert_model(n_clicks, close, elements, layout, is_open):

    user_id = current_user.username

    if n_clicks is None:
        return [False, [html.H5("No specs defined yet")]]

    else:
        # Keep elements that are either edges (have a source)
        # or elements that have a parent (nodes, not groups)
        elements = [elem for elem in elements if (("source" in elem["data"]) or
                                                  ("parent" in elem["data"]))]

        pipelines, classifiers = pipeline_creator.create_pipelines(elements,
                                                                   node_options)

        # Save pipelines to Redis (to be used in other modules)
        for pipe, clf in zip(pipelines, classifiers):
            redis_conn.set(f"{user_id}_pipeline_{clf}", dill.dumps(pipe))

        return [not is_open, [html.P(f"{i+1}) {str(pipeline)}")
                for (i, pipeline) in enumerate(pipelines)]]
