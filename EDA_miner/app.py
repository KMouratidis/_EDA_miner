"""
The main app is here. It takes the base menus from menus.py \
and puts them in the app.layout, then defines callbacks \
and finally has the if-name-main block necessary to run the app.

Dash callbacks:
    - high_level_tabs: On high-level tab selection, render \
                       the appropriate layout.
    - update_sidebar_menus: For the second level of tabs, show \
                            different sidebar menu.

Notes to others:
    You should probably not write code here, unless:
        - working on side-menus,
        - working on login system,
        - adding a new-high-level tab, or other new feature.
"""

import dash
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
from dash.exceptions import PreventUpdate
from menus import landing_page
from server import User
from flask_login import login_user
from werkzeug.security import check_password_hash
################## Private end ##################


app.layout = html.Div([

    dcc.Location(id='url', refresh=False),

    # for exporting figures aimed at PDF report generation
    dcc.Graph(id="saved_graph_configs1", style={"display": "none"}),
    dcc.Graph(id="saved_graph_configs2", style={"display": "none"}),

    ################## Private start ##################
    landing_page,
    ################## Private end ##################
    serve_layout(),
])


################## Private start ##################

@app.callback(Output("login_form", "style"),
              [Input("login_choice", "value")])
def show_login_input(value):
    """
    Show or hide the login menu.

    Args:
        value (str): yes/no.

    Returns:
        dict: Sets CSS `display` attribute.
    """

    if value == "yes":
        return {"display": "inline"}
    else:
        return {"display": "none"}


@app.callback([Output("main_page", "style"),
               Output("landing_page", "style"),
               Output("user_id", "children")],
              [Input("submit_login_choice", "n_clicks")],
              [State("session_id", "children"),
               State("username", "value"),
               State("password_input", "value")])
def go_to_main_page(n_clicks, session_id, username, password):
    """
    Return appropriate layout after submit page, hide the rest.

    Args:
        n_clicks (int):
        session_id:
        username:
        password:

    Returns:

    """

    if n_clicks is not None and n_clicks >= 1:
        outputs = [{"display": "inline"}, {"display": "none"}]
    else:
        outputs = [{"display": "none"}, {"display": "inline"}]

    # Do flask login
    if username is not None and len(username) >= 3:
        user = User.query.filter_by(username=username).first()
        if user:
            if check_password_hash(user.password, password):
                login_user(user)
                outputs += ["<registered_user>"]
                return outputs

            else:
                raise PreventUpdate()
    # else
    outputs += [session_id]

    return outputs

################## Private end ##################


# Input and Output defined in MainMenu
@app.callback(Output('url', 'pathname'),
              [Input('data_link', 'n_clicks'),
               Input('explore_link', 'n_clicks'),
               Input('analyze_link', 'n_clicks')])
def high_level_tabs(data_clicks, explore_clicks, analyze_clicks):
    """
    On high-level tab selection, render the appropriate layout.

    Args:
        tab (str): Selected top-level menu.

    Returns:
        list: The appropriate layout, or an empty list.
    """

    triggered_id = dash.callback_context.triggered[0]["prop_id"].split(".")[0]

    if triggered_id == 'data_link' and data_clicks:
        return "/dash/data"

    elif triggered_id == "explore_link" and explore_clicks:
        return "/dash/explore"

    elif triggered_id == "analyze_link" and analyze_clicks:
        return "/dash/analyze"

    else:
        return "/dash"


@app.callback(Output('selected_subpage', 'children'),
              [Input('url', 'pathname')])
def display_page(pathname):

    if pathname == "/dash/data":
        return data_view.layout
    elif pathname == "/dash//explore":
        return exploration_view.layout
    elif pathname == "/dash/analyze":
        return analyze_view.layout
    else:
        return [dcc.Location("redirect_to_main", pathname="/dash")]


@app.callback(Output('low_level_tabs_submenu', 'children'),
              [Input('level2_tabs', 'value')])
def update_sidebar_menus(level2_tabs):
    """
    For the second level of tabs, show different sidebar menu.

    Args:
        level2_tabs (str): Selected second-level menu.

    Returns:
        list: The appropriate layout, or an empty list.
    """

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


if __name__ == "__main__":
    # TODO: Implement user_id correctly:
    #       create a Redis entry with all `user_id`s that
    #       joined the session and cleanup for each of them

    # TODO: Consider making this an executable
    #       https://community.plot.ly/t/convert-dash-to-executable-file-exe/14222

    try:
        app.run_server(debug=True, host='0.0.0.0')

    finally:
        cleanup(r)

else:
    # Probably a deployment (we need it here because of Dash)
    # not having a layout defined in server.py
    server = app.server