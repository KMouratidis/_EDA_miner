
from dash.dependencies import Input, Output, State
import dash_core_components as dcc
import dash_html_components as html

import visdcc

from .server import app
from .upload import Upload_Options
from .view import View_Options
from .apis import API_Options
from .schemata import Schema_Options

from flask_login import current_user, login_required


menu_interactivity = visdcc.Run_js(id='close_sidebar', run="""
// show the button for opening the submenu
var elem = document.getElementById("open_menu2");
elem.style.display = "inline-block";
// and bind the appropriate function to it
elem.onclick = function(){openNav2()};
// do the same for the close button
var elem2 = document.getElementById("closebtn2");
elem2.onclick = function(){closeNav2()};

// redefine openNav
function openNav() {
    document.getElementById("sidenav").style.width = "220px";
    document.getElementById("dash_content").style.marginLeft = "220px";
    document.getElementById("open_menu").style.display = "none";
    document.getElementById("open_menu2").style.display = "inline-block";
    document.getElementById("open_menu2").style.opacity = 1;
}

// attach the new openNav
var elem3 = document.getElementById("open_menu");
elem3.onclick = openNav;
openNav()
""")

app.layout = html.Div(children=[

    html.Div(id="sidenav2", className="sidenav2", children=[
        html.A(html.I(className="fas fa-times"), className="closebtn2",
               id="closebtn2"),
        html.Div(id="sidenav2_contents"),
    ]),

    html.Span(id="open_menu2", className="open_menu2", children=[
        html.I(className="fas fa-angle-double-right"),
    ]),

    html.Div(children=[
        dcc.Tabs(id="level2_tabs", value='upload_data', children=[
            dcc.Tab(label='Upload Data', value='upload_data',
                    id="upload_data"),
            dcc.Tab(label='Connect to API', value='api_data',
                    id="api_data"),
            dcc.Tab(label='View Data', value='view_data',
                    id="view_data"),
            dcc.Tab(label="Edit data schema", value="edit_schema",
                    id="edit_schema")
        ]),

        html.Div(id="data-content"),
    ]),

    menu_interactivity
])




@app.callback(Output("sidenav2_contents", "children"),
              [Input('level2_tabs', 'value')])
def render_sidemenu(tab):
    return html.H4(tab)


@app.callback(Output('data-content', 'children'),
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

    if tab == 'upload_data':
        # TODO: This might need change, depending on whether we specify
        #       different privileges for logged-in users.
        return Upload_Options

    elif tab == "view_data":
        return View_Options()

    elif tab == "api_data":
        # TODO: This might need change when the login is implemented
        return API_Options

    elif tab == "edit_schema":
        return Schema_Options()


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
