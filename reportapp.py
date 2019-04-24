################## Private start ##################
"""
This module is meant to be used as a secondary server only for printing
PDFs made inside the `PDF_Layout` tab.

Dash callbacks:
    - load_stuff: On button click, load the layout exported
                  from the main app.

Notes to others:
    Improvements can definitely be made regarding handling of PDF printing,
    with particular need of javascript functionality. Help is most welcome
    here, and should be prioritized.
"""

from dash import Dash
import dash_core_components as dcc
import dash_html_components as html
from dash.dependencies import Input, Output

from utils import encode_image

import base64
import dill


external_stylesheets = ["https://stackpath.bootstrapcdn.com/bootstrap/4.3.1/css/bootstrap.min.css"]

reportapp = Dash(__name__, external_stylesheets=external_stylesheets)

reportapp.config['suppress_callback_exceptions'] = True
reportapp.config["TEMPLATES_AUTO_RELOAD"] = True
reportapp.config['SEND_FILE_MAX_AGE_DEFAULT'] = 0


reportapp.layout = html.Div([
    html.Button("Load", id="load"),
], id="layout")


@reportapp.callback(Output("layout", "children"),
                    [Input("load", "n_clicks")])
def load_stuff(_):
    """
    Load the layout exported from the main app when click.

    Args:
        _ (int): number of times the button was clicked, not important.

    Returns:
        pdf_layout (:obj:): loaded from bytes, the dash components
                            making up the PDF report.
    """

    with open("printable_layout.txt", "rb") as f:
        pdf_layout = dill.load(f)

    return pdf_layout


if __name__ == "__main__":
    reportapp.run_server(debug=True, host='0.0.0.0', port=8051)

################## Private end ##################
