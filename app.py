"""
    The main app is here. It takes the base menus from menus.py
    and puts them in the app.layout, then defines callbacks
    and finally has the if-name-main block necessary to run the app.

    You should probably not write code here.
"""


from dash.dependencies import Input, Output, State
import dash_core_components as dcc
import dash_html_components as html

from server import app
from utils import cleanup, r
from menus import serve_layout
from apps import data_view, exploration_view, analyze_view
from apps.exploration import Exploration, KPIs, Exploration3D
from apps.analyze import Model_Builder
################## Private start ##################
from menus import landing_page
################## Private end ##################


app.layout = html.Div([

    # for exporting figures aimed at PDF report generation
    dcc.Graph(id="saved_graph_configs1", style={"display": "none"}),
    dcc.Graph(id="saved_graph_configs2", style={"display": "none"}),

    ################## Private start ##################
    landing_page,
    ################## Private end ##################
    serve_layout(),
])


################## Private start ##################

# Show or display login form
@app.callback(Output("login_form", "style"),
              [Input("login_choice", "value")])
def show_login_input(value):
    if value == "yes":
        return {"display": "inline"}
    else:
        return {"display": "none"}


# Return appropriate layout after submit page
@app.callback([Output("main_page", "style"),
               Output("landing_page", "style"),
               Output("user_id", "children")],
              [Input("submit_login_choice", "n_clicks")],
              [State("session_id", "children"),
               State("username", "value")])
def go_to_main_page(n_clicks, session_id, username):
    if n_clicks is not None and n_clicks >= 1:
        outputs = [{"display": "inline"}, {"display": "none"}]
    else:
        outputs = [{"display": "none"}, {"display": "inline"}]

    if username is not None and len(username) >= 3:
        outputs += [username]
    else:
        outputs += [session_id]

    return outputs

################## Private end ##################


# Input and Output defined in MainMenu
@app.callback(Output('selected_subpage', 'children'),
              [Input('high_level_tabs', 'value')])
def high_level_tabs(tab):
    """
        For the first level of tabs, decide which submenu to
        return. Choices are: Data View, Exploratory Data Analysis
        and Modelling.
    """

    if tab == 'EDA':
        return exploration_view.layout
    elif tab == "modelling":
        return analyze_view.layout
    elif tab == "data":
        return data_view.layout
    else:
        return '404'


# Input and Output for the Sidebar, for each lower level tab
@app.callback(Output('low_level_tabs_submenu', 'children'),
              [Input('level2_tabs', 'value')])
def update_sidebar_menus(level2_tabs):
    """For the second level of tabs, show different sidebar menu."""

    if level2_tabs is not None:
        if level2_tabs == 'kpi':
            return Exploration.Graphs_Export + KPIs.Sidebar

        elif level2_tabs == "exploration":
            return Exploration.Graphs_Export + Exploration.Sidebar

        elif level2_tabs == "graphs3d":
            return Exploration.Graphs_Export + Exploration3D.Sidebar

        elif level2_tabs == 'model_builder':
            return Model_Builder.SideBar_modelBuilder

        elif level2_tabs == 'pipelines':
            return [html.H4(f"Tab is {level2_tabs}")]

        else:
            return [html.H4(f"Tab is {level2_tabs}")]

    else:
        return []


# Hide/display sidebar submenu
@app.callback(Output('low_level_tabs_submenu', 'style'),
              [Input('high_level_tabs', 'value')])
def high_level_tabs(tab):
    if tab not in ["EDA", "modelling"]:
        return {"display": "none"}
    else:
        return {"display": "inline"}


if __name__ == "__main__":
    # TODO: Implement user_id correctly:
    # create a Redis entry with all `user_id`s that
    # joined the session and cleanup for each of them

    # TODO: Consider making this an executable
    #       https://community.plot.ly/t/convert-dash-to-executable-file-exe/14222

    try:
        app.run_server(debug=True, host='0.0.0.0')

    finally:
        cleanup(r)
