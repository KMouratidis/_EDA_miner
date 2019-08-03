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

from dash.dependencies import Input, Output, State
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

################## Private start ##################
from flask_login import current_user, login_required
################## Private end ##################


# TODO: This might need to get moved to a higher module
def get_available_choices(redis_conn, user_id):
    """
    Get datasets available to user.

    Args:
        redis_conn (`redis.Redis`):
        user_id (str): Session/user id.

    Returns:
        [list(dict), dict]: A list of options to be used for making \
                            dropdowns, and a dict of the available \
                            dataset keys (and their mapped data).
    """

    results = {
        "twitter_api": redis_conn.get(f"{user_id}_twitter_api_handle"),
        "gsheets_api": redis_conn.get(f"{user_id}_gsheets_api_data"),
        "reddit_api": redis_conn.get(f"{user_id}_reddit_api_handle"),
        "spotify_api": redis_conn.get(f"{user_id}_spotify_api_handle"),
    }

    # Since non-logged in users have this string pre-appended we need to
    # remove not the first but the three-first words
    if user_id.startswith("python_generated_ssid_"):
        splitter = 4
    ################## Private start ##################
    else:
        splitter = 1
    ################## Private end ##################

    # Quandl-retrieved datasets (may be many, thus we pattern-match redis keys)
    quandl_datasets = [x.decode() for x
                       in redis_conn.keys(f"{user_id}_quandl_api_*")]
    results.update({"_".join(q.split("_")[splitter:]): q
                    for q in quandl_datasets})

    # user-uploaded datasets (may be many, thus we pattern-match redis keys)
    user_datasets = [x.decode() for x
                     in redis_conn.keys(f"{user_id}_user_data_*")]
    results.update({"_".join(q.split("_")[splitter:]): q
                    for q in user_datasets})

    options = [
        {'label': k, 'value': k}
        for k, v in results.items() if v is not None
    ]
    if len(options) < 1:
        options = [{'label': "No uploaded data yet", 'value': "no_data"}]

    return options, results


app.layout = html.Div(children=[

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


@app.callback(Output('visuals-content', 'children'),
              [Input('level2_tabs', 'value')])
@login_required
def tab_subpages(tab):
    """
    Given the low-level tab choice, render the appropriate view.

    Args:
        tab (str): the low-level tab.
        user_id (str): the user/session uid.

    Returns:
        A list of HTML-dash components, usually within a div.
    """

    user_id = current_user.username

    # TODO: This check for data existence might be slow.
    #       It would be good to test/review and improve it.
    #       ** Update: Removed the `results` from downstream
    #       view since it wasn't being used. Consider just
    #       reworking `get_available_choices`.
    options, results = get_available_choices(r, user_id)
    if all(v is None for k,v in results.items()):
        return [html.H4("No data currently uploaded")]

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
