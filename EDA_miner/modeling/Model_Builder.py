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
import dash_bootstrap_components as dbc
from inspect import getfullargspec

from .server import app, redis_conn
from utils import create_dropdown, get_data_schema, get_dataset_options
from .styles import cyto_stylesheet
from .models import pipeline_creator, pipeline_classes
from .models.graph_structures import Graph
from .models.graph_structures import node_options, ml_options
from .models.graph_structures import prebuilt_pipelines

import dill
from flask_login import current_user


SideBar_modelBuilder = []

add_node_options = [
    {"label": model['label'], "value": model['node_type']}
    for model in ml_options
]

actions = ["add", "remove", "update", "prebuilt", "connect"]


def Model_Builder_Layout():

    # When the user first visits the tab, create a default pipeline.
    user_id = current_user.username
    initial_graph = Graph(prebuilt="default")
    redis_conn.set(f"{user_id}_pipelines_current", dill.dumps(initial_graph))
    removal_options = initial_graph.available_nodes_for_removal()

    return html.Div([
        html.Div([

            # The left side with the options
            html.Div(id="model_choices", children=[

                # Add a node
                html.Div([
                    # We need a button because the user might want to
                    # add multiple nodes of the same type, and it also
                    # makes sense for most cases, I guess
                    dcc.Dropdown(options=add_node_options, multi=False,
                                 id="add_new_node_type"),
                    html.Button("Add a node", id="add_nodes"),

                ], className="parameterMenu"),

                # Remove node
                html.Div([
                    # We need to update the delete options when nodes
                    # are added or deleted, and since it cannot be both
                    # Input and Output we need the button as an middle step
                    dcc.Dropdown(multi=False, id="remove_old_node",
                                 options=removal_options),
                    html.Button("Remove node", id="remove_nodes"),

                ], className="parameterMenu"),

                # Update a node / modify params
                html.Div([
                    # Divs that will contain the dropdown & radio buttons
                    # for the user choices of parameters. Update is kinda
                    # special because you need to tap a node and get input
                    # from Cytoscape.
                    html.Div(id="parameters_dropdown"),
                    html.Div(id="parameter_values_div"),

                    html.Button("Update node parameters", id="update_nodes"),

                ], className="parameterMenu"),

                # Choose prebuilt pipeline
                html.Div([
                    dcc.Dropdown(multi=False, id="prebuilt_model_choice",
                                 options=[
                                     {"value": k, "label": k}
                                     for (k, v) in prebuilt_pipelines.items()
                                 ]),
                    html.Button("Load prebuilt pipeline", id="prebuilt_nodes"),

                ], className="parameterMenu"),

                # Connect selected nodes
                html.Div([
                    html.Button("Connect selected nodes", id="connect_nodes"),
                ], className="parameterMenu"),

            ], className="col-sm-2"),

            # The network graph
            html.Div([
                cyto.Cytoscape(
                    id='cytoscape-graph',
                    layout={'name': "preset"},
                    style={"height": "600px"},
                    elements=initial_graph.render(),
                    stylesheet=cyto_stylesheet,
                )
            ], className="col-sm-10"),

        ], className="row"),

        # A hidden div to get the outputs of all the graph operations.
        # Mainly used as a convenience for separating callbacks.
        html.Div([

            # Divs for the callbacks to work.
            *[html.Div(id=f"{action}_div")
              for action in actions],

            # Likewise, but for modals
            *[dbc.Modal([
                dbc.ModalHeader("Graph successfully updated."),
                dbc.ModalBody(id=f"{action}_modal_new_values")
            ], id=f"{action}_modal", is_open=False)
                for action in actions],

            dbc.Modal([
                dbc.ModalHeader("Graph successfully updated."),
                dbc.ModalBody(id="featmaker_div")
            ], id="featmaker_modal")


        ], id="hidden_div", style={"display": "none"}),
    ])


# Get the signatures from the generic Graph class
for action, func in zip(actions, [Graph.add, Graph.remove, Graph.update,
                                  Graph.prebuilt, Graph.connect]):

    extra_state = []
    if action == "update":
        extra_state.append(State("cytoscape-graph", "tapNodeData"))
    elif action == "connect":
        extra_state.append(State("cytoscape-graph", "selectedNodeData"))

    # The `callback` parameter is necessary because otherwise `action`
    # would evaluate to "connect" (the "current" value of `action` in
    # the global scope). Passing it as a kwarg is one way of handling it.
    @app.callback([Output(f"{action}_div", "children"),
                   Output(f"{action}_modal", "is_open"),
                   Output(f"{action}_modal_new_values", "children")],
                  [Input(f"{action}_nodes", "n_clicks")],
                  [State(f"{action}_{param}", "value")
                   for param in getfullargspec(func).args[1:]]+extra_state)
    def update_nodes(n_clicks, *values, callback=action):

        if all(x is None for x in values):
            raise PreventUpdate()

        user_id = current_user.username

        # Get or create the current model
        curr_model = dill.loads(redis_conn.get(f"{user_id}_pipelines_current"))

        # Update it
        curr_model.dispatch(callback, *values)

        # Save the modified model
        redis_conn.set(f"{user_id}_pipelines_current", dill.dumps(curr_model))

        # Dummy return. The explicit string conversion is needed because
        # the various values are not of the same type.
        return n_clicks, True, html.P(f"{callback.capitalize()} --> "
                                      f"{', '.join(str(x) for x in values)}")


# We get the divs as input just we need to trigger an update via
# callback. The graph is actually rendered in python and after
# each independent action. Also, the remove nodes dropdown is a
# special case. Since we can only remove nodes that exist in the
# graph, it needs to be updated as soon as the graph is update.
@app.callback([Output("cytoscape-graph", "elements"),
               Output("remove_old_node", "options")],
              [Input(f"{action}_div", "children")
               for action in actions])
def update_nodes(*n_clicks):
    if all(x is None for x in n_clicks):
        raise PreventUpdate()

    user_id = current_user.username

    # Get the current model
    curr_model = dill.loads(redis_conn.get(f"{user_id}_pipelines_current"))

    # Get the current nodes as options for the remove_node_dropdown
    removal_options = curr_model.available_nodes_for_removal()

    return curr_model.render(), removal_options


# Show the available parameter options for the selected node type / model
@app.callback(Output("parameters_dropdown", "children"),
              [Input("cytoscape-graph", "tapNodeData")])
def show_configurable_parameters(tap_node):

    # EXTRA SPECIAL case. More than special pizzas and prizes.
    if tap_node == "feat_maker":

        user_id = current_user.username

        # Get the current model
        curr_model = dill.loads(redis_conn.get(f"{user_id}_pipelines_current"))
        input_nodes = curr_model.input_nodes

        return html.Div([

            # Select columns to use in the feature maker
            dcc.Dropdown(id="featmaker_selected_cols"),

            # Open the feature maker menu
            html.Button("Open FeatureMaker menu.", id="open_featmaker",
                        n_clicks=0)
        ])

    # Default value
    options = [{"label": "No options available", "value": "none"}]
    if tap_node is not None:
        # e.g. lin_reg003 -> lin_reg
        model_type = tap_node["id"][:-4]

        model_class = node_options[model_type]["model_class"]
        parameters = list(model_class.modifiable_params.keys())

        # If the new options are empty, keep the old ones
        options = [{"label": arg, "value": arg}
                   for arg in parameters] or options

    return dcc.Dropdown(multi=False, id="update_parameters", clearable=False,
                        options=options, value=options[0]["value"]),


# According to the choice of parameter, render the choices for its values
@app.callback(Output("parameter_values_div", "children"),
              [Input("update_parameters", "value")],
              [State("cytoscape-graph", "tapNodeData")])
def show_parameter_values(parameter, tap_node):

    try:
        model_type = tap_node["id"][:-4]
        model_class = node_options[model_type]["model_class"]

        if model_type == "input_file":
            options = get_dataset_options(redis_conn)

        else:
            options = [{"label": str(val), "value": val}
                       for val in model_class.modifiable_params[parameter]]

        default_value = options[0]["value"]

        return dcc.RadioItems(value=default_value, options=options,
                              id="update_parameter_values",
                              labelStyle={'display': 'inline-block',
                                          'margin': '5px'})

    except (KeyError, TypeError):
        # KeyError: This happens when the tapped node changes. And/or we get
        #           no modifiable parameters for the tapped node's model_class.
        # TypeError: This happens when no node is tapped.
        return []


@app.callback(Output("featmaker_modal", "is_open"),
              [Input("open_featmaker", "n_clicks")])
def open_featmaker_modal(n_clicks):
    if n_clicks > 0:
        return True
    return False


@app.callback(Output("featmaker_div", "children"),
              [Input("featmaker_modal", "is_open")])
def render_featmaker_div(is_open):
    if not is_open:
        return []

    user_id = current_user.username

    # Get the current model
    curr_model = dill.loads(redis_conn.get(f"{user_id}_pipelines_current"))

    return html.Div([
        html.Table(
            # Header
            [html.Tr([html.Th(col) for col in ['Column name',
                                               'Assigned symbol']])] +
            # Body
            [html.Tr([
                html.Td(col),
                html.Td(col),
            ]) for col in [5,6]]
        ),

    ])

#
# ================ OLD ================
#

# Callback for SYMPY 1
# @app.callback(Output("data_holder", "children"),
#               [Input("modify_option_dropdown", "value")],
#               [State("modify_option_dropdown", "options")])
# def button_adder(selected, options):
#
#     # Looping over all the options enforces (hopefully the correct) order
#     selected_columns = {col["value"]: col["value"] for col in options
#                         if col["value"] in selected}
#     all_columns = {col["value"]: col for col in options}
#
#     return [
#         html.Br(),
#         html.Br(),
#
#         html.Table(
#             # Header
#             [html.Tr([html.Th(col) for col in ['Column name',
#                                                'Assigned symbol']])] +
#             # Body
#             [html.Tr([
#                 html.Td(col),
#                 html.Td(col),
#             ]) for col in selected]
#         ),
#
#         dcc.Textarea(id="text_input"),
#
#         dcc.Store(id="mapping_store", data={"selected_columns": selected_columns,
#                                             "all_columns": all_columns})
#     ]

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
