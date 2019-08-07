"""
This module defines the available graphs and creates the interface \
for the 2D dashboard.

Global Variables:
    - Sidebar: To be used for creating side-menus.

Functions:
    - Exploration_Options: Generate the layout of the dashboard.
    - make_trace: Create a plotly trace (plot element).
    - make_trace_menu: Helper function to create modals and trace menus.

Dash callbacks:
    - plot: Plot the graph according to user choices.
    - render_variable_choices: Update menu of dcc components for the user \
                               to choose plotting options.
    - toggle_modal: Open/close the modal for choosing a graph type, per trace.
    - update_graph_choice: Update the value (plot choice) of the respective \
                           button and its label.
    - dummy_add_trace: Show ("add") or hide ("remove") traces windows.
    - toggle_modal: Notify when a graph is exported.

Notes to others:
    You should only write code here with caution. You can use this \
    module to add new buttons, input, or other interface-related, \
    element, or maybe a new type of graph (in which case implement \
    it in `graphs.graphs2d.py`).
"""

import dash
from dash.exceptions import PreventUpdate
from dash.dependencies import Input, Output, State
import dash_core_components as dcc
import dash_html_components as html

import dash_bootstrap_components as dbc

from .server import app, redis_conn
from utils import create_dropdown, get_data_schema
from .graphs.graphs2d import graph2d_configs
from .graphs.utils import create_button

import dill


Sidebar = []

max_traces = 7


def make_trace_menu(n):
    """
    Helper function to create modals and trace menus.

    Args:
        n (int): The number/id of trace menu.

    Notes:
        Each trace needs a modal with buttons, a menu for choices, \
        and a callback to update the graph (probably with a "plot" button).
    """

    buttons = []
    for graph_type, (label, *_) in graph2d_configs.items():
        buttons.append(create_button(graph_type, label, n))

    # modal with buttons for graphs
    modal = html.Div([
        dbc.Modal([
            dbc.ModalHeader("Choose a graph type"),
            dbc.ModalBody([
                "2D graphs: ",

                html.Div(buttons)

            ]),
            dbc.ModalFooter(
                dbc.Button("Close", id=f"close_choose_graph_{n}", className="ml-auto")
            )
        ], id=f"modal_choose_graph_{n}")
    ])

    div = html.Div([

        # Holds the name AND opens a modal for graph selection
        html.Button("Scatterplot", value="scatterplot",
                    id=f"graph_choice_{n}", n_clicks=0),

        # Available buttons and choices for plotting
        html.Div(create_dropdown("X variable", options=[],
                                 multi=False, id=f"xvars_{n}")),

        html.Div(create_dropdown("Y variable", options=[],
                                 multi=False, id=f"yvars_{n}")),

        ], style={"display": "none"}, id=f"trace_{n}")

    return modal, div


def Exploration_Options(options):
    """
    Generate the layout of the dashboard.

    Args:
        options (list(dict)): Available datasets as options for `dcc.Dropdown`.

    Returns:
        A Dash element or list of elements.
    """

    modals, divs = list(zip(*[make_trace_menu(x)
                              for x in range(max_traces)]))

    return html.Div(children=[

        html.Div([

            html.Button("Add trace", id="add_trace", n_clicks=0),
            html.Button("Remove trace", id="remove_trace", n_clicks=0),

            html.Div(modals, id="modals"),

            # Choose a dataset
            html.Div(create_dropdown("Available datasets", options,
                                     multi=False, id="dataset_choice"),
                     className="vertical_dropdowns"),


            # The variable choices
            html.Div([
                *divs
            ], id="traces", style={
                "backgroundColor": "gray",
                "display": "inline-block",
                "verticalAlign": "top",
                "margin": "5px"
            }),

            html.Div(id="traces_maker"),
            # This is here to count the children
            html.Div(0, id="hidden_div", style={"display": "none"}),

        ], className="col-sm-3"),


        html.Div([
            # The graph itself
            dcc.Graph(id="graph"),
        ], className="col-sm-9"),
    ], className="row")


# For as many traces as are allowed, create their respective callbacks
for n in range(max_traces):

    # When the button (or graph buttons) is clicked, open/close the modal
    @app.callback(Output(f"modal_choose_graph_{n}", "is_open"),
                  [Input(f"graph_choice_{n}", "n_clicks"),
                   Input(f"close_choose_graph_{n}", "n_clicks")] + [
                      Input(graph_type + f"_{n}", "n_clicks")
                      for graph_type in graph2d_configs.keys()
                  ],
                  [State(f"modal_choose_graph_{n}", "is_open")])
    def toggle_modal(n1, n2, *rest):
        """
        Open/close the modal for choosing a graph type, per trace.

        Args:
            n1 (int): Number of button clicks, graph selection button.
            n2 (int): Number of button clicks, close menu button.
            *rest (list(int)): Number of button clicks, for all graph types \
                               for all traces.

        Returns:
            bool: Whether to open or close the modal.
        """

        *rest, is_open = rest

        if n1 or n2:
            return not is_open

        return is_open


    @app.callback([Output(f"graph_choice_{n}", "children"),
                   Output(f"graph_choice_{n}", "value")],
                  [Input(graph_type + f"_{n}", "n_clicks")
                   for graph_type in graph2d_configs.keys()])
    def update_graph_choice(*inputs):
        """
        Update the value (plot choice) of the respective button and its label.

        Args:
            *inputs: The different plots (icons) for all shown/hidden traces \
                     for every graph type (total: max_traces * graph_types).

        Returns:
            list(str): The label and value of the various buttons, per \
                       trace menu.
        """

        if all(x is None for x in inputs):
            raise PreventUpdate()

        triggered = dash.callback_context.triggered[0]["prop_id"]
        triggered_id = triggered.split(".")[0]

        # [:-2] to discard n
        return graph2d_configs[triggered_id[:-2]][0], triggered_id[:-2]


    @app.callback([Output(f"xvars_{n}", "options"),
                   Output(f"yvars_{n}", "options")],
                  [Input("dataset_choice", "value")])
    def render_variable_choices(dataset_choice):
        """
        Update menu of dcc components for the user to choose plotting options.

        Args:
            dataset_choice (str): Name of the dataset.

        Returns:
            list(list(dict)): Variable options passed to `dcc.Dropdown`.
        """

        if dataset_choice is None:
            raise PreventUpdate()

        df_schema = get_data_schema(dataset_choice, redis_conn)["types"]
        options = [
            {'label': col[:35], 'value': col}
            for col in df_schema.keys()
        ]

        return [options, options]


@app.callback([Output(f"trace_{n}", "style")
               for n in range(max_traces)] + [
                Output("hidden_div", "children")],
              [Input("add_trace", "n_clicks"),
               Input("remove_trace", "n_clicks")],
              [State("hidden_div", "children")])
def dummy_add_trace(add_trace, remove_trace, n_children):
    """
    Show ("add") or hide ("remove") traces windows.

    Args:
        add_trace (int): Number of button clicks.
        remove_trace (int): Number of button clicks.
        n_children (int): Number of traces currently showing.

    Returns:
        list(dict): The styles (i.e. shown/hidden) of the trace menus.
    """

    triggered = dash.callback_context.triggered[0]["prop_id"]
    triggered_id = triggered.split(".")[0]

    if triggered_id == "remove_trace":
        # "Close" the last one
        n_children -= 2

    if add_trace > 0:
        styles = []
        for _ in range(n_children + 1):
            styles.append({
                "display": "inline-block",
                "backgroundColor": "lightgray",
                "padding": "10px",
                "verticalAlign": "top",
                "margin": "20px"
            })

        for _ in range(n_children + 1, max_traces):
            styles.append({"display": "none"})

        if len(styles) > max_traces:
            print("Reached the limit!")
            raise PreventUpdate()

        return [*styles, n_children + 1]

    else:
        raise PreventUpdate()


@app.callback(Output("graph", "figure"),
              [Input("hidden_div", "children")]+[
               Input(f"graph_choice_{n}", "value")
               for n in range(max_traces)]+[
                  Input(f"xvars_{n}", "value")
                  for n in range(max_traces)]+[
                  Input(f"yvars_{n}", "value")
                  for n in range(max_traces)],
              [State("dataset_choice", "value")])
def plot(*params):
    """
    Plot the graph according to user choices.

    Args:
        *params (list): Number of traces, the choices of graph types, the \
                        choices of x variables, the choices of y variables, \
                        and the dataset choice.

    Returns:
        dict: The figure to be plotted.
    """

    *params, dataset_choice = params

    n_children, graph_choices, xvars, yvars = (
        params[0],
        params[1:max_traces+1],
        params[max_traces+1:2*max_traces+1],
        params[2*max_traces+1:]
    )

    if dataset_choice is None:
        raise PreventUpdate()

    # Get the dataset here and pass it to the make_trace
    df = dill.loads(redis_conn.get(dataset_choice))

    traces = []
    # This will iterate only for as many n_children
    for i, graph_choice, x_var, y_var in zip(list(range(n_children)),
                                             graph_choices,
                                             xvars, yvars):

        if any(x is None for x in [i, graph_choice, x_var, y_var]):
            raise PreventUpdate()

        new_traces = make_trace(graph_choice, x_var, y_var, df)
        traces.extend(new_traces)

    return {
        "data": traces,
        "layout": {}
    }


def make_trace(graph_choice, xvar, yvar, df):
    """
    Create a plotly trace (plot element).

    Args:
        graph_choice (str): The type of graph to create.
        xvar (str): `x-axis` of the graph.
        yvar (str): `y-axis`.
        df (`pd.DataFrame`): The data to plot.

    Returns:
        list(`plotly.go.*`): Plotly traces.
    """

    func = graph2d_configs[graph_choice][-1]

    traces = []
    # Graph choices
    if graph_choice in ['line_chart', 'heatmap', 'filledarea', 'errorbar',
                        'density2d', 'barchart', 'scatterplot']:
        traces.append(func(df[xvar], df[yvar], name=yvar))

    elif graph_choice == 'histogram':
        traces.append(func(df[xvar]))

    elif graph_choice == 'bubble_chart':
        size = [20, 40, 60, 80, 100, 80, 60, 40, 20, 40]
        traces.append(func(df[xvar], df[yvar], size=size, name=yvar))

    elif graph_choice == 'pie':
        vals = df.groupby(xvar).count().iloc[:, 0]
        labels = df[xvar].unique()
        traces.append(func(x=labels, y=vals))

    return traces
