################## Private start ##################

from dash import Dash
import dash_core_components as dcc
import dash_html_components as html
from dash.dependencies import Input, Output, State

import base64
import plotly.graph_objs as go
import dill
import dash_daq as daq

external_stylesheets = ["https://stackpath.bootstrapcdn.com/bootstrap/4.3.1/css/bootstrap.min.css"]

reportapp = Dash(__name__, external_stylesheets=external_stylesheets)

reportapp.config['suppress_callback_exceptions'] = True
reportapp.config["TEMPLATES_AUTO_RELOAD"] = True
reportapp.config['SEND_FILE_MAX_AGE_DEFAULT'] = 0


def encode_image(image_path):
    return 'data:image/png;base64,{}'.format(base64.b64encode(
        open(image_path, 'rb').read()).decode())

reportapp.layout = html.Div([
    html.Button("Load", id="load"),
], id="layout")

@reportapp.callback(Output("layout", "children"),
              [Input("load", "n_clicks")])
def load_stuff(n_clicks):
    with open("printable_layout.txt", "rb") as f:
        pdfLayout = dill.load(f)

    return pdfLayout


if __name__ == "__main__":
    reportapp.run_server(debug=True, host= '0.0.0.0', port=8051)

################## Private end ##################
