"""
    To be implemented.
"""
import dash
import dash_bootstrap_components as dbc
import dash_core_components as dcc
import dash_html_components as html


#from utils import load_df, r, create_dropdown


body = dbc.Container(
    [
        dbc.Row(
            [
                dbc.Col(
                    [html.H2("Available datasets:"),
                    dcc.Dropdown(options = [{'label': 'oti na nai'}],
                                 multi=False, id="dataset_choice_econ"),
                    ],
                    dbc.Row(
                    [html.H3("Available Econometrics MOdel:"),
                    dcc.Dropdown(options = [{'label': 'Arch'}],
                                 multi=False, id="model_choice_econ"),
                    ]),
                    md=4,
                ),
                dbc.Col(
                    [
                        html.H2("Graph"),
                        dcc.Graph(
                            figure={"data": [{"x": [1, 2, 3], "y": [1, 4, 9]}]}
                        ),
                    ]
                ),
            ]
        )
    ],
    className="mt-4",
)

app = dash.Dash(__name__, external_stylesheets=[dbc.themes.BOOTSTRAP])

app.layout = html.Div([body])

if __name__ == "__main__":
    app.run_server()
