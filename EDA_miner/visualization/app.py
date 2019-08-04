"""
This module takes care of the menu and choices provided when the \
"Explore & Visualize" high-level tab is selected.

Dash callbacks:
    - tab_subpages: Given the low-level tab choice, render the \
                    appropriate view.

Notes to others:
    You should probably not write code here, unless you are defining \
    a new level-2 tab. Here you can find all visuals-generating \
    functionality. Implementations go to their own modules down the \
    package hierarchy, in `apps.exploration`
"""

from dash.dependencies import Input, Output
import dash_core_components as dcc
import dash_html_components as html


from .server import app, r
from .Exploration import Exploration_Options
from .Exploration3D import Exploration3D_Options
from .Networks import Network_Options
from .Maps import Map_Options
from .KPIs import KPI_Options
from .PDF_report import PDF_report_options
from .TextVisualizations import TextViz_Options
from .DashboardMaker import Dashboard_Options
from utils import interactive_menu, get_dataset_options

from flask_login import login_required


app.layout = html.Div(children=[

    *interactive_menu(outputElem="sidenav2_contents"),

    html.Div(children=[
        dcc.Tabs(id="level2_tabs", value='exploration', children=[
            dcc.Tab(label='Exploratory analysis', value='exploration',
                    id="exploration"),
            dcc.Tab(label='Key performance indicators', value='kpi',
                    id="kpi"),
            dcc.Tab(label='3D graphs', value='graphs3d',
                    id="graphs3d"),
            dcc.Tab(label='Maps & Geoplotting', value='maps',
                    id="maps"),
            dcc.Tab(label='Network graphs', value='networks',
                    id="networks"),
            dcc.Tab(label='Text visualizations', value='textviz',
                    id="textviz"),
            dcc.Tab(label='PDF report', value='pdf_report',
                    id="pdf_report"),
            dcc.Tab(label='Dashboard Maker', value='dashboard',
                    id="dashboard"),
        ]),

        # Placeholder div for actual contents
        html.Div(id="visuals-content"),
    ]),
])


# TODO: Any sidemenus, if any, should be added here.
# TODO: This probably needs to become one with the next callback.
@app.callback(Output("sidenav2_contents", "children"),
              [Input('level2_tabs', 'value')])
def render_sidemenu(tab):
    return html.H4(tab)


@app.callback(Output('visuals-content', 'children'),
              [Input('level2_tabs', 'value')])
@login_required
def tab_subpages(tab):
    """
    Given the low-level tab choice, render the appropriate view.

    Args:
        tab (str): the low-level tab.

    Returns:
        A list of HTML-dash components, usually within a div.
    """

    # TODO: This check for data existence might be slow.
    #       It would be good to test/review and improve it.
    #       ** Update: Removed the `results` from downstream
    #       view since it wasn't being used. Consider just
    #       reworking `get_available_choices`.
    options = get_dataset_options(r)

    # each view should handle on its own how changing
    # the dataset is handled
    if tab == 'exploration':
        return Exploration_Options(options)

    elif tab == 'kpi':
        return KPI_Options(options)

    elif tab == "graphs3d":
        return Exploration3D_Options(options)

    elif tab == "maps":
        return Map_Options(options)

    elif tab == "networks":
        return Network_Options(options)

    elif tab == "textviz":
        return TextViz_Options()

    elif tab == "pdf_report":
        return PDF_report_options()

    elif tab == "dashboard":
        return Dashboard_Options

    else:
        # In case someone messes with the underlying HTML/JS
        # and chooses a non-allowed tab
        return [html.H4("Invalid choice")]


if __name__ == "__main__":
    # Normally you would run from here. Now it doesn't work for a few
    # reasons: 1) The "login_required" above has not been initialized
    # at the app level but at the project level, so either remove it
    # or use login_manager = LoginManager(app.server), 2) Upon
    # defining the app (see .server) we passed "requests_pathname_prefix"
    # which cause Dash to look at the wrong place for the static files,
    # so remove that too, and 3) Imports are defined as relative imports
    # so you need to care care of that too.
    app.run_server()
