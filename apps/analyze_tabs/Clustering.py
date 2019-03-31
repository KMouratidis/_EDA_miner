"""
    To be implemented.
"""

from dash.dependencies import Input, Output, State
import dash_core_components as dcc
import dash_html_components as html

from server import app
from utils import load_df, r, create_dropdown, mapping
from apps.data_tabs.View import get_data


def Clustering_Options(options, results):

    return html.Div(children=[
        # Choose a dataset
        html.Div(create_dropdown("Available datasets:", options,
                                 multi=False, id="dataset_choice_clustering"),
                 style={'width': '30%',
                        'display': 'inline-block',
                        'margin':"10px"}
        ),

        # Choose an algorithm
        html.Div(create_dropdown("Choose algorithm type",
                options=[
                    {'label': 'DBSCAN', 'value': 'dbscan'},
                    {'label': 'K-Means Clustering', 'value': 'kmc'},
                ], multi=False, id="algo_choice_clustering"),
                 style={'width': '30%', 'display': 'inline-block',
                        'margin':"10px"}
        ),

        ## Two empty divs to be filled by callbacks
        # Available choices for fitting
        html.Div(id="variable_choices_clustering"),

        # The results
        html.Div(id="training_results_clustering"),
    ])


@app.callback(Output("variable_choices_clustering", "children"),
              [Input("dataset_choice_clustering", "value"),
               Input("algo_choice_clustering", "value")],
              [State("user_id", "children")])
def render_variable_choices_clustering(dataset_choice, algo_choice_clustering,
                                       user_id):
    """
        This callback is used in order to create a menu of dcc components
        for the user to choose for altering across datasets.
    """

    df = get_data(dataset_choice, user_id)

    # Make sure all variables have a value before returning choices
    if any(x is None for x in [df, dataset_choice, algo_choice_clustering]):
        return [html.H4("Select dataset and algorithm first.")]

    options = [{'label': col[:35], 'value': col} for col in df.columns]

    layout = [
        html.Div(create_dropdown("X variable(s)", options,
                                       multi=True, id="xvars_clustering"),
                       style={'width': '30%', 'display': 'inline-block',
                              'margin':"10px"}),
        html.Div(create_dropdown("Target not applicable", options,
                                       multi=False, id="yvars_clustering"),
                       style={'width': '30%', 'display': 'none',
                              'margin':"10px"}),
    ]

    return layout


@app.callback(
    Output("training_results_clustering", "children"),
    [Input("xvars_clustering", "value"),
     Input("yvars_clustering", "value")],
    [State('algo_choice_clustering', "value"),
     State("user_id", "children"),
     State("dataset_choice_clustering", "value")])
def fit_clustering_model(xvars, yvars, algo_choice_clustering,
                  user_id, dataset_choice):
    """
        This callback takes all available user choices and, if all
        are present, it fits the appropriate model.
    """

    df = get_data(dataset_choice, user_id)

    ## Make sure all variables have a value before fitting
    if any(x is None for x in [xvars, df, dataset_choice,
                               algo_choice_clustering]):
        return {}

    # We have the dictionary that maps keys to models so use that
    model = mapping[algo_choice_clustering]()

    model.fit(df[xvars])

    return [html.H4(f"Clustering model scored: {model.score(df[xvars])}")]
