
import dash
import dash_core_components as dcc
import dash_html_components as html

layouts = {}




layouts["/home/kmourat/GitHub/EDA_miner/EDA_miner/models"] = html.Div([
html.H2("""models.py"""), 
html.Br(), html.Div([
	html.P("""This module collects / defines the various models. It also initializes the login manager since if we were to put it into app_extensions it would cause circular dependencies (or we would have to take our User model code there)."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""User(db.Model, UserMixin): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""ORM class for the user."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""load_user(user_id): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Callback to reload the user object (from the docs)"""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""unauthorized(): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.H3("""The user tries to access a view they are not authorized for. NUKE EM!!"""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""html or dash elements, essentially a 401"""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

])



layouts["/home/kmourat/GitHub/EDA_miner/EDA_miner/exceptions"] = html.Div([
html.H2("""exceptions.py"""), 
html.Br(), html.Div([
	html.P("""This module contains custom exceptions, simply to help with debugging and logging. This is still experimental."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""UnexpectedResponse(Exception): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Created primarily to inform about failed requests to (REST) APIs."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

])



layouts["/home/kmourat/GitHub/EDA_miner/EDA_miner/model_server"] = html.Div([
html.H2("""model_server.py"""), 
html.Br(), html.Div([
	html.P("""Dummy script, supposed to run the standalone modeling app."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

])



layouts["/home/kmourat/GitHub/EDA_miner/EDA_miner/viz_server"] = html.Div([
html.H2("""viz_server.py"""), 
html.Br(), html.Div([
	html.P("""Dummy script, supposed to run the standalone visualization app."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

])



layouts["/home/kmourat/GitHub/EDA_miner/EDA_miner/users_mgt"] = html.Div([
html.H2("""users_mgt.py"""), 
html.Br(), html.Div([
	html.P("""This module is responsible for creating the database storing the users, and defining actions for user management."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""add_user(username, password, email): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Create new user in the database."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""username (str): User name. Case-sensitive & unique."""),
	html.P("""password (str): User password. Ensure strength during registration."""),
	html.P("""email (str): A validated email address."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""None"""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""del_user(username): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Delete a user from the database."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""username (str): User name. Does not handle logic."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""None"""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""show_users(): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Prints the list of available users."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""None"""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""update_password(user_id, password): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Update the password for the specified user."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""user_id (int): The user id, as in the database."""),
	html.P("""password (str): The HASHED password."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""None"""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

])



layouts["/home/kmourat/GitHub/EDA_miner/EDA_miner/docs_server"] = html.Div([
html.H2("""docs_server.py"""), 
html.Br(), html.Div([
	html.P("""Dummy script, supposed to run the standalone docs app."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

])



layouts["/home/kmourat/GitHub/EDA_miner/EDA_miner/app_extensions"] = html.Div([
html.H2("""app_extensions.py"""), 
html.Br(), html.Div([
	html.P("""Use this module to collect all the extensions used. These can be defined in other modules, but do import them here and then from here to `wsgi.py`."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

])



layouts["/home/kmourat/GitHub/EDA_miner/EDA_miner/utils"] = html.Div([
html.H2("""utils.py"""), 
html.Br(), html.Div([
	html.P("""This module provides utilities, functions, and other code that is meant to be used across the app. This may undergo changes soon."""),
	html.P(""""""),
	html.H3("""Functions:"""),
	html.Li(""" cleanup: Clean up after the Dash app exits."""),
	html.Li(""" create_dropdown: Create a dropdown with a title."""),
	html.Li(""" create_table: Creates a `dash_table.DataTable` given a `pd.DataFrame`."""),
	html.Li(""" create_trace_dropdown: Create a menu item for traces."""),
	html.Li(""" get_dataset_options: Get datasets available to user as options for                            `dcc.Dropdown`."""),
	html.Li(""" get_data_schema: Get a dict with the specified dataset's schema."""),
	html.Li(""" hard_cast_to_float: Convert to float or return 0."""),
	html.Li(""" interactive_menu: Create the necessary elements for the sidemenus                         to become interactive."""),
	html.Li(""" save_schema: Save the schema including a preview for the data."""),
	html.Li(""" parse_contents: Decode uploaded files and store them in Redis."""),
	html.Li(""" redis_startup: Connect to a Redis server & handle startup."""),
	html.P(""""""),
	html.H3("""Global variables:"""),
	html.Li(""" r: A Redis connection that is used throughout the app."""),
	html.Li(""" mapping: A dict that maps tags to sklearn models meant for                creating dropdowns and used in `apps.analyze` modules."""),
	html.P(""""""),
	html.H3("""Notes to others:"""),
	html.P("""You should probably not write code here, unless you are adding functions aimed at being used by many lower-level modules. Some of the functions here will later be moved to lower-level     modules (e.g. `pretty_print_tweets`)."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""cleanup(redis_conn): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Clean up after the Dash app exits."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""redis_conn: `redis.Redis` object."""),
	html.P(""""""),
	html.H3("""Further details:"""),
	html.P("""Flush every key stored in the Redis database. If there are users that have logged in and uploaded data, store         those on disk."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""create_dropdown(name, options, **kwargs): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Create a dropdown with a title."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""name (str): the title above the dropdown."""),
	html.P("""options (list(dict)): dictionaries should contain keys at least                              the keys (label, value)."""),
	html.P("""**kwargs: keyword-value pairs. Accepts any keyword-arguments                   that can be passed to `dcc.Dropdown`."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""list: an H5 and the Dropdown."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""create_trace_dropdown(name, options, **kwargs): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Create a menu item for traces. Same as above, but different style."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""name (str): the title above the dropdown."""),
	html.P("""options (list(dict)): dictionaries should contain keys at least                              the keys (label, value)."""),
	html.P("""**kwargs: keyword-value pairs. Accepts any keyword-arguments                   that can be passed to `dcc.Dropdown`."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""list: an H5 and the Dropdown."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""create_table(df, table_id="table", columns=None): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Creates a `dash_table.DataTable` given a `pandas.DataFrame`."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""df (`pandas.DataFrame`): the data."""),
	html.P("""table_id (str, optional): id of the table element for usage                                   with dash callbacks."""),
	html.P("""columns (list(dict)): the column data passed to the data table."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""A `dash_table.DataTable` with pagination."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""get_dataset_options(redis_conn): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Get datasets available to user as options for `dcc.Dropdown`."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""redis_conn (`redis.Redis`): Connection to a Redis database."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""list(dict): A list of options to be used for making                     dropdowns for variables."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""get_data_schema(dataset_key, redis_conn): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Get a dict with the specified dataset's schema. The schema contains three keys: types (int, float, ...), subtypes (binary, email, ...),     and head (5 rows from the `pd.DataFrame` sample)."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""dataset_key (str): the key used by the Redis server                            to store the data."""),
	html.P("""redis_conn (`redis.Redis`): Connection to a Redis database."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""dict: The dataset schema"""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""get_variable_options(dataset_key, redis_conn): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Get available variables / columns as options for `dcc.Dropdown`."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""dataset_key (str): the key used by the Redis server                            to store the data."""),
	html.P("""redis_conn (`redis.Redis`): Connection to a Redis database."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""list(dict): A list of options to be used for making                     dropdowns for variables."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""hard_cast_to_float(x): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Convert to float or return 0."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""x (anything): will be type-casted or 0'ed."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""float."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""interactive_menu(output_elem_id): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Create the necessary elements for the sidemenus to become interactive."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""output_elem_id (str): The id for the div with the contents                           of the sidemenu."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""list: Dash elements, the sidebar, its buttons, and the               JS script to be run."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""interactive_menu(output_elem_id): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""// open the navigation bar"""),
	html.P("""openNav()"""),
	html.P(""""""),
	html.P("""// show the button for opening the submenu"""),
	html.P("""var elem = document.getElementById("open_menu2");"""),
	html.P("""elem.style.display = "inline-block";"""),
	html.P("""// and bind the appropriate function to it"""),
	html.P("""elem.onclick = function(){openNav2()};"""),
	html.P(""""""),
	html.P("""// do the same for the close button"""),
	html.P("""var elem2 = document.getElementById("closebtn2");"""),
	html.P("""elem2.onclick = function(){closeNav2()};"""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""save_schema(key, types, subtypes, head, redis_conn, redis_kwargs={}): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Save the schema including a preview for the data."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""key (str): The Redis key where to save the data."""),
	html.P("""types (dict): Mapping of columns to data types."""),
	html.P("""subtypes (dict): Mapping of columns to secondary data types."""),
	html.P("""head (`pd.DataFrame`): The first 5 rows of the data."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""bool: Whether Redis successfully stored the key."""),
	html.P(""""""),
	html.P("""TODO: This can probably be dumped to a regular SQL database"""),
	html.P("""or a document storage database (i.e. MongoDB)."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""parse_contents(contents, filename, date, user_id, redis_conn): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Decode uploaded files and store them in Redis."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""contents (str): The content of the file to be decoded."""),
	html.P("""filename (str): Name of uploaded file."""),
	html.P("""date (str): (modification?) date of the file."""),
	html.P("""user_id (str): The user for whom to fetch data."""),
	html.P("""redis_conn (`redis.Redis`): The connection to the desired database."""),
	html.P(""""""),
	html.H3("""Further details:"""),
	html.P("""After decoding the uploaded file, handle any remaining operations here. This was stolen from the dash docs. Currently         it only supports csv, xls(x), json, and feather file types."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""redis_startup(): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Connect to a Redis server & handle startup."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""`redis.Redis`: a connection to a Redis server."""),
	html.P(""""""),
	html.H3("""Further details:"""),
	html.P("""Connects to a Redis server on its default port (6379) and is also responsible for any other startup operations needed such         as reading the data from the previous use."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

])



layouts["/home/kmourat/GitHub/EDA_miner/EDA_miner/forms"] = html.Div([
html.H2("""forms.py"""), 
html.Br(), html.Div([
	html.P("""This module collects the forms of the site that need at least some degree of serious implementation (e.g. for security concerns), like the logins. Even if you can, don't try to create forms for Dash forms; unless you are also willing to teach us :)"""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""LoginForm(FlaskForm): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Login form for the main flask app."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""RegisterForm(FlaskForm): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Register form for the main flask app. Currently not used. May only be     used for creating an admin panel."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""ResetPassword(FlaskForm): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Reset password after receiving a randomized URL."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""ChangePassword(ResetPassword): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Change password form for the main flask app."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""ForgotPassword(FlaskForm): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Request the reset of password form for the main flask app."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

])



layouts["/home/kmourat/GitHub/EDA_miner/EDA_miner/layouts"] = html.Div([
html.H2("""layouts.py"""), 
html.Br(), html.Div([
	html.P("""Similar to `styles.py`, this module is mean as a collection of layouts to be used across the dash app. A layout is about what components exist in any view (e.g. html elements) whereas a style is about... styling! Styles are implemented as functions to allow use with different parameters."""),
	html.P(""""""),
	html.H3("""Functions:"""),
	html.Li(""" default_2d: Layout for most plotly graphs."""),
	html.Li(""" default_3d: Layout for 3D graphs, not implemented."""),
	html.Li(""" default_kpi: Layout for KPI graphs, not implemented."""),
	html.P(""""""),
	html.H3("""Classes:"""),
	html.Li(""" PDF_Layout1: A sample PDF layout, more to be added. Implemented as a class out of convenience, may be changed later.                    Usage: `PDF_Layout1.render(x_axis, y_axis)`."""),
	html.P(""""""),
	html.H3("""Notes to others:"""),
	html.P("""Feel free to tamper with all of the functions and classes below and/or add your own. Beware that in some cases (e.g. defining a new PDF layout) you might need to make changes in other files,     or at least wait till needed functionality is added."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""default_2d(xvars, yvars): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Default `go.Layout` for 2D graphs."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""xvars: str, title of the x-axis."""),
	html.P("""yvars: str, title of the y-axis."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""A `go.Layout` instance."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""default_3d(xvars, yvars, zvars): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Default `go.Layout` for 3D graphs. Currently same as default_2d."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""xvars: str, title of the x-axis."""),
	html.P("""yvars: str, title of the y-axis."""),
	html.P("""zvars: str, currently not used."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""A `go.Layout` instance."""),
	html.P(""""""),
	html.H3("""Todo:"""),
	html.P("""This needs a better implementation"""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""default_kpi(xvars, yvars): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Default `go.Layout` for KPI graphs. Currently same as default_2d."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""xvars: str, title of the x-axis."""),
	html.P("""yvars: str, title of the y-axis."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""A `go.Layout` instance."""),
	html.P(""""""),
	html.H3("""Todo:"""),
	html.P("""This might need a better implementation"""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

])



layouts["/home/kmourat/GitHub/EDA_miner/EDA_miner/__init__"] = html.Div([
html.H2("""__init__.py"""), 
html.Br(), html.Div([
	html.H3("""Welcome to EDA Miner!"""),
	html.P(""""""),
	html.H3("""Usage walk-through:"""),
	html.P("""We strive to create a simple and intuitive interface. The app is meant to be run in a central server and accessed via web, but can of course be run locally, too."""),
	html.P(""""""),
	html.P("""Upon visiting the page you will be directed to the homepage. You can log-in to access the various apps available to you, such as apps for data handling, where you upload your own datasets, connect to APIs, view the data you have, or update the inferred data schema, When viewing your data, each API displays data in different ways, although actually using those data is not yet implemented (May 2019)."""),
	html.P(""""""),
	html.P("""As soon as you have uploaded a dataset (or you want to work on example data), a good second stop would be the "Visualization" app. Here you will find options to plot your data; each sub-tab contains a different class of visualizations."""),
	html.Li(""" Exploratory analysis: contains all the 2D graphs, including                             matplotlib-generated pairplots."""),
	html.Li(""" Key performance indicators: currently implements only a baseline graph, but we plan to implement functionality so you can create your own KPIs, and we want to add additional                                   analysis tools."""),
	html.Li(""" 3D graphs: currently only plots 3D scatterplots."""),
	html.Li(""" Network graphs: use Cytoscape.js to create graph/network                       visualizations, allowing various layout choices."""),
	html.Li(""" Text visualizations: currently only allow for creating simple word clouds (from given text), but plans for further integration and more visualizations include                            word vector visualization."""),
	html.Li(""" PDF report: allows you to create reports using the figures you plot in the other tabs (using the "export graph                   config" buttons) and add custom text, headers, titles."""),
	html.P(""""""),
	html.P(""""""),
	html.P("""The third main app is the "Modeling" app, where you are able to use your data to train Machine Learning models. The Model builder can be used to create more advanced pipelines (including defining your own features). The default steps are to first define the model fully (or some features may not work), then go over every node you want to customize and change its node options, and when you're done export the model ("convert to model" button). Finally, head over to the "Pipelines trainer" tab, select and train your model. If you want to run simpler models, the "Single Model" tab has you covered with the most common types of machine learning problems."""),
	html.P(""""""),
	html.P(""""""),
	html.H3("""Project structure:"""),
	html.P("""Contributors wanting to familiarize themselves with the project structure can take a look at the contributor guidelines (https://github.com/KMouratidis/EDA_miner_public/blob/master/CONTRIBUTING.md). You can also go through all the files and read the module docstrings that have rough guidelines about contributions. In the Python     spirit, feel free to completely ignore them."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

])



layouts["/home/kmourat/GitHub/EDA_miner/EDA_miner/wsgi"] = html.Div([
html.H2("""wsgi.py"""), 
html.Br(), html.Div([
	html.P("""This is the main application from which to run EDA Miner. Use a command like `gunicorn wsgi:application`. It is also here where you can add new apps."""),
	html.P(""""""),
	html.H3("""Notes to others:"""),
	html.P("""* To add a new app follow the instructions below (steps 0 - 4). If the app doesn't need login then skip steps 2.1 - 2.3. Also skip the 0th step     if it is not a Dash app."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

])



layouts["/home/kmourat/GitHub/EDA_miner/EDA_miner/data_server"] = html.Div([
html.H2("""data_server.py"""), 
html.Br(), html.Div([
	html.P("""Dummy script, supposed to run the standalone data app."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

])



layouts["/home/kmourat/GitHub/EDA_miner/EDA_miner/google_analytics/app"] = html.Div([
html.H2("""app.py"""), 
html.Br(), html.Div([
	html.P("""TBW..."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""ganalytics_connect(client_email, private_key): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Connect to a Google Analytics account. Doesn't seem to be     memoizable. Google throws `googleapiclient.errors.HttpError: 401`."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

])



layouts["/home/kmourat/GitHub/EDA_miner/EDA_miner/dash_rnd/_imports_"] = html.Div([
])



layouts["/home/kmourat/GitHub/EDA_miner/EDA_miner/dash_rnd/ResizeDraggable"] = html.Div([
html.Br(), html.H3("""ResizeDraggable(Component): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""ExampleComponent is an example component."""),
	html.P("""It takes a property, `label`, and"""),
	html.P("""displays it."""),
	html.P("""It renders an input with the property `value`"""),
	html.P("""which is editable by the user."""),
	html.P(""""""),
	html.H3("""Keyword arguments:"""),
	html.Li(""" children (dash component; optional)"""),
	html.Li(""" id (string; optional): The ID used to identify this component in Dash callbacks"""),
	html.Li(""" label (string; required): A label that will be printed when this component is rendered."""),
	html.Li(""" value (string; optional): The value displayed in the input"""),
	html.Li(""" minWidth (number; optional)"""),
	html.Li(""" minHeight (number; optional)"""),
	html.Li(""" x (number; optional)"""),
	html.Li(""" y (number; optional)"""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

])



layouts["/home/kmourat/GitHub/EDA_miner/EDA_miner/dash_rnd/__init__"] = html.Div([
])



layouts["/home/kmourat/GitHub/EDA_miner/EDA_miner/data/view"] = html.Div([
html.H2("""view.py"""), 
html.Br(), html.Div([
	html.P("""This module provides views for the data (tables, lists of tweets, etc)."""),
	html.P(""""""),
	html.H3("""Global Variables:"""),
	html.Li(""" View_Options: Generate the layout for inspecting available datasets."""),
	html.P(""""""),
	html.H3("""Functions:"""),
	html.Li(""" get_available_choices: Get datasets available to user."""),
	html.P(""""""),
	html.H3("""Dash callbacks:"""),
	html.Li(""" display_subdataset_choices: Show/hide input field for Quandl API."""),
	html.Li(""" render_table: Create a display for the chosen dataset."""),
	html.Li(""" display_reddit_posts: For the Reddit API, allow the user to                             specify a subreddit to get data from."""),
	html.P(""""""),
	html.H3("""Note to others:"""),
	html.P("""You should probably not write code here, UNLESS you defined a     new connection to an API, or are doing refactoring."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""View_Options(): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Generate the layout for inspecting available datasets."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""A Dash element or list of elements."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""render_table(dataset_key): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Create a display for the chosen dataset."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""dataset_key (str): Value from the dropdown. It is the Redis                            key for the dataset."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""list: A list of dash components."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

])



layouts["/home/kmourat/GitHub/EDA_miner/EDA_miner/data/server"] = html.Div([
html.H2("""server.py"""), 
html.Br(), html.Div([
	html.P("""This module is only here because of the Dash app spanning multiple files. General configurations of the underlying app and server go here as well."""),
	html.P(""""""),
	html.H3("""Global Variables:"""),
	html.Li(""" app: The Dash server, imported everywhere that a dash callback            needs to be defined."""),
	html.Li(""" r: The connection to Redis."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

])



layouts["/home/kmourat/GitHub/EDA_miner/EDA_miner/data/upload"] = html.Div([
html.H2("""upload.py"""), 
html.Br(), html.Div([
	html.P("""This module provides an interface for uploading and handling of files."""),
	html.P(""""""),
	html.H3("""Global Variables:"""),
	html.Li(""" Upload_Options: Generate the layout for uploading datasets."""),
	html.P(""""""),
	html.H3("""Dash callbacks:"""),
	html.Li(""" parse_uploads: Load and store the uploaded data."""),
	html.P(""""""),
	html.H3("""Notes to others:"""),
	html.P("""You should probably not write code here, unless you mean to implement new filetype uploads or other types of upload handling,     or other similar functionality."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""parse_uploads(list_of_contents, list_of_names, """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Load and store the uploaded data."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""list_of_contents (list(bytes)): The file contents that need to                                         be parsed."""),
	html.P("""list_of_names (list(str)): The original filenames."""),
	html.P("""list_of_dates (list(str)): The modification (?) dates of files."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""list: A list of dash components."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

])



layouts["/home/kmourat/GitHub/EDA_miner/EDA_miner/data/app"] = html.Div([
html.Br(), html.H3("""render_sidemenu(tab): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Render the menu in the side-navbar."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""tab (str): The tab the user is currently on."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""A Dash element or list of elements."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""tab_subpages(tab): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Given the low-level tab choice, render the appropriate view."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""tab (str): The tab the user is currently on."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""A list of HTML-dash components, usually within a div."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

])



layouts["/home/kmourat/GitHub/EDA_miner/EDA_miner/data/apis"] = html.Div([
html.H2("""apis.py"""), 
html.Br(), html.Div([
	html.P("""This module defines the interface for connecting to APIs. It renders the appropriate layout according to the tab chosen."""),
	html.P(""""""),
	html.H3("""Global Variables:"""),
	html.Li(""" API_Options: Generate the layout for connecting to APIs. This is automatically generated for the APIs                    defined in `api_connectors.connectors_mapping`."""),
	html.P(""""""),
	html.H3("""Dash callbacks:"""),
	html.Li(""" render_api_login_form: Render the appropriate login form."""),
	html.Li(""" parse_credentials (multiple): Create callbacks for every API login form, based on their                                     connectors' function arguments."""),
	html.Li(""" get_data_from_api (multiple): Create callbacks for every API                                     fetch_data function."""),
	html.P(""""""),
	html.H3("""Notes to others:"""),
	html.P("""You probably do not want to write ANY code here. If you want to define a new API connection do it in `api_layouts` conforming to the abstract base class interface and it will be automatically     added here."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""render_api_login_form(api_choice): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Render the appropriate login form. It takes the choice of API and searches the mappings for the layout. A different layout is returned     accoring to login status."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""api_choice (str): One of the supported APIs."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""A Dash element or list of elements."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""parse_credentials(n_clicks, api_choice, *func_params): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Create callbacks for every API login form, based on their connectors' function arguments. This reads the various connect functions and gets their arguments. **Note that the first argument         is `self` so we need the rest of the arguments."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""n_clicks (int): Number of button clicks."""),
	html.P("""api_choice (str): One of the supported APIs."""),
	html.P("""*func_params (list): Depending on the selected api and its connector function, the list of arguments                                  it needs to receive, in order."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""A Dash element or list of elements."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""get_data_from_api(n_clicks, api_choice, *func_params): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Create callbacks for every API success form, based on their connectors' function arguments. This reads the various fetch_data functions and gets their arguments. **Note that the first argument         is `self` so we need the rest of the arguments."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""n_clicks (int): Number of button clicks."""),
	html.P("""api_choice (str): One of the supported APIs."""),
	html.P("""*func_params (list): Depending on the selected api and its fetch_data function, the list of                                  arguments it needs to receive, in order."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""A Dash element or list of elements."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

])



layouts["/home/kmourat/GitHub/EDA_miner/EDA_miner/data/__init__"] = html.Div([
html.H2("""__init__.py"""), 
html.Br(), html.Div([
	html.H3("""Developer notes:"""),
	html.H3("""Some suggestions on what could be done:"""),
	html.Li(""" Implementing the editing and filtering of datasets."""),
	html.Li(""" A "download" button for datasets that were modified."""),
	html.Li(""" More API connections."""),
	html.Li(""" Prettier interfaces."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

])



layouts["/home/kmourat/GitHub/EDA_miner/EDA_miner/data/schemata"] = html.Div([
html.Br(), html.H3("""Schema_Options(): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Generate the layout of the dashboard."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""A list of Dash elements."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""schema_table(df, types, subtypes): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Helper to create the table. Dash's DataTable doesn't allow for dropdowns to only some rows so we create our own where the first row is the head, the second rows are like head but have dropdowns     for picking types"""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""df (`pd.DataFrame`): The dataset."""),
	html.P("""types (dict): The types from the data schema."""),
	html.P("""subtypes (dict): The subtypes from the data schema."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""A Dash element containing the table."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""update_schema(n_clicks, table_colnames, row_types, row_subtypes, """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Update the dataset schema. This function takes the html elements from the table head (containing column names) and its first two rows (containing dropdowns with the data types/subtypes), parses     them and stores them in redis."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""n_clicks (int): Number of button clicks."""),
	html.P("""table_colnames (dict): The head (`html.Thead`) of the table,                                as a Dash dict."""),
	html.P("""row_types (dict): The first table row (`html.Tr`) containing                           the Dash dropdown dict with the data types."""),
	html.P("""row_subtypes (dict): The first table row (`html.Tr`) containing                              the Dash dropdown dict with the data subtypes."""),
	html.P("""dataset_choice (str): Name of dataset."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""list(str, bool): A message and a boolean for a browser alert."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""show_schema(dataset_choice): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Show the schema for the dataset and allow the user to modify it."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""dataset_choice (str): Name of dataset."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""list: A list of dash components. The custom table."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

])



layouts["/home/kmourat/GitHub/EDA_miner/EDA_miner/data/data_utils/api_layouts"] = html.Div([
html.H2("""api_layouts.py"""), 
html.Br(), html.Div([
	html.P("""This module collects the layouts for connecting to the various APIs."""),
	html.P(""""""),
	html.H3("""Functions:"""),
	html.Li(""" success_message: Notify the user for successful connection."""),
	html.P(""""""),
	html.H3("""Global variables:"""),
	html.Li(""" twitter_layout: 4 input fields and a button."""),
	html.Li(""" gsheets_layout: 2 input fields and a button."""),
	html.Li(""" reddit_layout: 2 input fields and a button."""),
	html.Li(""" quandl_layout: 2 input fields and a button."""),
	html.Li(""" spotify_layout: 2 input fields and a button."""),
	html.P(""""""),
	html.H3("""Notes to others:"""),
	html.P("""You should probably not write code here, unless adding     a new API connection."""),
	html.P(""""""),
	html.P("""IMPORTANT: When designing layouts ALWAYS pre-append the input elements with the API name, and ALWAYS name each input id according to the names of the variables of the respective API     connector."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""success_message(api): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Utility to provide feedback on successful connections."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""api (str): Name / key of the API."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""list: A list of Dash elements."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""save_data_and_schema(self, df, key, take_sample=True, ex=None): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Helper to infer schema and save the it along with the data."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""df (`pd.DataFrame`): The data to save."""),
	html.P("""key (str): The name of the dataset (subreddit, twitter account                        quandl tag, etc)."""),
	html.P("""take_sample (bool): Whether to sample the data or not."""),
	html.P("""ex (int): In how many seconds to expire the data (given to Redis)."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""None"""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""connect(self, *args, **kwargs): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Connect, save the API object, and change state."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""fetch_data(self, *args, **kwargs): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Get data and return a preview"""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""login_layout(self): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Create a Dash layout for accepting credentials for login."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""success_layout(self): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Create a Dash layout after a successful login, and a menu         to fetch data."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""pretty_print(df): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Display the sample in a appealing manner, given a DataFrame. This is only displayed prettily here, the `view` module only         shows tables."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""connect(self, consumer_key, consumer_secret, access_token_key, """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Connect to Twitter API."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""fetch_data(self, acc_name): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Get tweets by the specified user."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""acc_name (str): The account name / handle from Twitter."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""`pd.DataFrame`: A sample of the fetched data."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""login_layout(self): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Create a Dash layout for accepting credentials for login."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""success_layout(self): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Create a Dash layout after a successful login, and a menu         to fetch data."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""pretty_print(df): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Display the sample in a appealing manner, given a DataFrame. This is only displayed prettily here, the `view` module only         shows tables."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""connect(self): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Connect to Google Sheets API."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""fetch_data(self, gspread_key): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Connect to a certain spreadsheet, and get all its sheets using it's key e.g. full address: https://docs.google.com/spreadsheets/d/1802UymlFPQE2uvk_T8XI3kX1kWniYOngS6sQSnXoe2U/         You might need to change file permissions."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""gspread_key (str): The ID of the spreadhseet to fetch."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""`pd.DataFrame`: A sample of the fetched data."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""login_layout(self): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Create a Dash layout for accepting credentials for login."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""success_layout(self): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Create a Dash layout after a successful login, and a menu         to fetch data."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""pretty_print(df): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Display the sample in a appealing manner, given a DataFrame. This is only displayed prettily here, the `view` module only         shows tables."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""connect(self, client_id, client_secret): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Connect to Reddit API."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""fetch_data(self, subreddit_choice, limit): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Fetch the `limit` latest posts from the specified subreddit."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""subreddit_choice (str): The name of the subreddit to fetch."""),
	html.P("""limit (int): How many topics to fetch."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""`pd.DataFrame`: A sample of the fetched data."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""login_layout(self): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Create a Dash layout for accepting credentials for login."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""success_layout(self): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Create a Dash layout after a successful login, and a menu         to fetch data."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""pretty_print(df): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Display the sample in a appealing manner, given a DataFrame. This is only displayed prettily here, the `view` module only         shows tables."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""connect(self, client_email, private_key): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Connect to a Google Analytics account."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""fetch_data(self, metrics): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Fetch Google Analytics (realtime) data for the selected metrics."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""metrics (list(str)): The metrics to fetch, e.g.: pageviews."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""`pd.DataFrame`: A sample of the fetched data."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""login_layout(self): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Create a Dash layout for accepting credentials for login."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""success_layout(self): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Create a Dash layout after a successful login, and a menu         to fetch data."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""pretty_print(df): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Display the sample in a appealing manner, given a DataFrame. This is only displayed prettily here, the `view` module only         shows tables."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""connect(self, client_id, client_secret): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Connect to Spotify API."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""fetch_data(self, category="toplists"): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Fetch information about Spotify playlists in a given category."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""category (str): The category in Spotify for playlists, e.g.:                             "toplists"."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""`pd.DataFrame`: A sample of the fetched data."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""login_layout(self): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Create a Dash layout for accepting credentials for login."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""success_layout(self): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Create a Dash layout after a successful login, and a menu         to fetch data."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""pretty_print(df): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Display the sample in a appealing manner, given a DataFrame. This is only displayed prettily here, the `view` module only         shows tables."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""connect(self, api_key): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Connect to Quandl API."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""fetch_data(self, dataset_tag): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Fetch a dataset from Quandl."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""dataset_tag (str): The dataset tag in Quandl, e.g. "NSE/OIL"."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""`pd.DataFrame`: A sample of the fetched data."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""login_layout(self): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Create a Dash layout for accepting credentials for login."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""success_layout(self): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Create a Dash layout after a successful login, and a menu         to fetch data."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""pretty_print(df): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Display the sample in a appealing manner, given a DataFrame. This is only displayed prettily here, the `view` module only         shows tables."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

])



layouts["/home/kmourat/GitHub/EDA_miner/EDA_miner/data/data_utils/schema_heuristics"] = html.Div([
html.Br(), html.H3("""can_into_date(col): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""# Can handle with various separators # e.g.: "-" or "/" or " "     # (time MUST be separated with ":")"""),
	html.P("""YYYY"""),
	html.P("""YYYY-MM"""),
	html.P("""MM-YYYY"""),
	html.P("""YYYY-MM-DD"""),
	html.P("""MM-DD-YYYY"""),
	html.P("""DD-MM-YYYY"""),
	html.P("""DD-MM-YYYY-HRS:MIN"""),
	html.P("""June 1995"""),
	html.P("""03 June 1995"""),
	html.P("""03 Jun 1995"""),
	html.P("""03 June 1995 15:32"""),
	html.P("""15:32 16 Jun 2015"""),
	html.P("""15:32 16th Jun 2015"""),
	html.P("""15:32 Jun 16th 2015"""),
	html.P(""""""),
	html.P("""# Partially handles"""),
	html.P("""15:32  # assumed: Today"""),
	html.P(""""""),
	html.P("""# Cannot handle"""),
	html.P("""YYYY-DD-MM"""),
	html.P(""""""),
	html.P("""# Incorrectly handles"""),
	html.P("""int"""),
	html.P("""float"""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""can_into_categorical(col, threshold=None): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Convert to categorical IF the unique values are smaller than     some threshold."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""can_into_int(col): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Attempt to convert to int."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""column_name_match(col_name, list_of_words, match_threshold=55): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Helper for matching column names to a list of words."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""infer_types(df, is_sample=False): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Guess data types."""),
	html.P("""float > int > datetime > categorical > string"""),
	html.P(""""""),
	html.P("""1. "Unsafe" assumption. Try to infer datatypes by using directly        "tests" / "transformations"."""),
	html.P("""2. "Lenient" assumption. Pass once over column headers and try to guess the column. Apply the "test" / "transformation" to see if        it works. Overwrite if necessary."""),
	html.P("""3. Try to guess subtypes."""),
	html.P("""4. Anything the user explicitly corrects."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""df (`pd.DataFrame`): Dataframe on which to run data type inference."""),
	html.P("""is_sample (`bool`): If True then df will be treated as being a sample."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""list(dict): Types and subtypes. Each dictionary has the column                     names as keys and the types as values."""),
	html.P(""""""),
	html.H3("""Todo:"""),
	html.P("""When saving these make sure that the 1st and 2nd are marked as         inferred while the 3rd is marked as "ground truth"."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

])



layouts["/home/kmourat/GitHub/EDA_miner/EDA_miner/data/data_utils/__init__"] = html.Div([
html.H2("""__init__.py"""), 
html.Br(), html.Div([
	html.H3("""Developer notes:"""),
	html.P(""""""),
	html.P("""The modules here are for implementing utilities needed by higher-level"""),
	html.H3("""modules. Some suggestions on what could be done:"""),
	html.Li(""" Add new API connections (note: you need to implement both"""),
	html.P("""the connector and define a layout/form)."""),
	html.Li(""" Fix the bug that made me pollute the whole file with those"""),
	html.P("""ugly debugger layouts."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

])



layouts["/home/kmourat/GitHub/EDA_miner/EDA_miner/data/data_utils/api_connectors"] = html.Div([
html.H2("""api_connectors.py"""), 
html.Br(), html.Div([
	html.P("""This module collects the layouts for connecting to the various APIs."""),
	html.P(""""""),
	html.H3("""Functions:"""),
	html.Li(""" twitter_connect: Connect to the Twitter API."""),
	html.Li(""" google_sheets_connect: Connect to the Google Sheets API."""),
	html.Li(""" reddit_connect: Connect to the Reddit API."""),
	html.Li(""" spotify_connect: Connect to the Spotify API."""),
	html.P(""""""),
	html.H3("""Notes to others:"""),
	html.P("""You should probably not write code here, unless adding     a new API connection (or improving existing ones)."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""api_connect(api_choice, *args, **kwargs): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Connect to the selected API. A function that serves as the front end to all others, abstracting them away. ALso stores the API     handle in Redis for later usage."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""api_choice (str): A key in `connectors_mapping`."""),
	html.P("""*args: Arguments to be passed to the appropriate API connector."""),
	html.P("""**kwargs: Keyword arguments to be passed to the appropriate                   API connector."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""bool: Whether everything succeeded or not (an exception was raised)."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

])



layouts["/home/kmourat/GitHub/EDA_miner/EDA_miner/data/data_utils/ganalytics_metrics"] = html.Div([
])



layouts["/home/kmourat/GitHub/EDA_miner/EDA_miner/visualization/server"] = html.Div([
html.H2("""server.py"""), 
html.Br(), html.Div([
	html.P("""This module is only here because of the Dash app spanning multiple files. General configurations of the underlying app and server go here as well."""),
	html.P(""""""),
	html.H3("""Global Variables:"""),
	html.Li(""" app: The Dash server, imported everywhere that a dash callback            needs to be defined."""),
	html.Li(""" redis_conn: The connection to Redis."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

])



layouts["/home/kmourat/GitHub/EDA_miner/EDA_miner/visualization/kpis"] = html.Div([
html.H2("""kpis.py"""), 
html.Br(), html.Div([
	html.P("""This module is about building and viewing KPIs. The user should be able to view more advanced graphs and also create their own indicators."""),
	html.P(""""""),
	html.H3("""Global Variables:"""),
	html.Li(""" Sidebar: To be used for creating side-menus."""),
	html.P(""""""),
	html.H3("""Functions:"""),
	html.Li(""" KPI_Options: Generate the layout of the dashboard."""),
	html.P(""""""),
	html.H3("""Dash callbacks:"""),
	html.Li(""" render_variable_choices_kpi: Create a menu of dcc components for                                    the user to choose  plotting options."""),
	html.Li(""" plot_graph_kpi: Plot the graph according to user choices."""),
	html.P(""""""),
	html.H3("""Notes to others:"""),
	html.P("""Contributions are greatly needed and encouraged here. Main functionality is still lacking in this part. You can use this module to add new buttons, input, or other interface-related, element, or maybe a new type of graph (in which case implement it in `graphs.kpis.py`). Working on exporting KPI graphs is     also encouraged."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""KPI_Options(options): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Generate the layout of the dashboard."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""options (list(dict)): Available datasets as options for `dcc.Dropdown`."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""A Dash element or list of elements."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""render_variable_choices_kpi(dataset_choice): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Create a menu of dcc components for the user to choose     plotting options."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""dataset_choice (str): Name of the dataset."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""list(list(dict)): Key-value pairs to be input as                           `dcc.Dropdown` options."""),
	html.P(""""""),
	html.H3("""Notes on implementation:"""),
	html.P("""Currently only one type of KPI graph is supported, but more should be added later on. Additionally, work should be done         on building custom KPIs and maybe graphs."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""plot_graph_kpi(xvars, yvars, secondary_yvars, dataset_choice): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Plot the graph according to user choices."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""xvars (str): `x-axis` of the graph."""),
	html.P("""yvars (str or list(str)): `y-axis`, can be multiple."""),
	html.P("""secondary_yvars: `bar-chart` variable."""),
	html.P("""dataset_choice (str): Name of dataset."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""dict: A dictionary holding a plotly figure including layout."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

])



layouts["/home/kmourat/GitHub/EDA_miner/EDA_miner/visualization/app"] = html.Div([
html.H2("""app.py"""), 
html.Br(), html.Div([
	html.P("""This module takes care of the menu and choices provided when the "Explore & Visualize" high-level tab is selected."""),
	html.P(""""""),
	html.H3("""Dash callbacks:"""),
	html.Li(""" tab_subpages: Given the low-level tab choice, render the                     appropriate view."""),
	html.Li(""" render_sidemenu: Render the menu in the side-navbar."""),
	html.P(""""""),
	html.H3("""Notes to others:"""),
	html.P("""You should probably not write code here, unless you are defining a new level-2 tab. Here you can find all visuals-generating functionality. Implementations go to their own modules down the     package hierarchy, in `apps.exploration`"""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""render_sidemenu(tab): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Render the menu in the side-navbar."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""tab (str): The tab the user is currently on."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""A Dash element or list of elements."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""tab_subpages(tab): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Given the low-level tab choice, render the appropriate view."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""tab (str): The tab the user is currently on."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""A Dash element or list of elements."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

])



layouts["/home/kmourat/GitHub/EDA_miner/EDA_miner/visualization/dashboard_maker"] = html.Div([
html.H2("""dashboard_maker.py"""), 
html.Br(), html.Div([
	html.P("""This module *will* contain the DashboardMaker, a tool that helps you make your own dashboards, or at least get graphs and text in, move them around and resize them."""),
	html.P(""""""),
	html.H3("""Global Variables:"""),
	html.Li(""" Dashboard_Options: Generate the layout of the dashboard."""),
	html.P(""""""),
	html.H3("""Dash callbacks:"""),
	html.Li(""" display_output: Currently dummy function to create the dashboard."""),
	html.P(""""""),
	html.H3("""Notes to others:"""),
	html.P("""Feel free to work both here and in the `dash_rnd`, we really need it."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""display_output(n_clicks, children): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Currently dummy function to create the dashboard."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""n_clicks (int): Number of button clicks."""),
	html.P("""children (list): Current items on the dashboard."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""A Dash element or list of elements."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

])



layouts["/home/kmourat/GitHub/EDA_miner/EDA_miner/visualization/__init__"] = html.Div([
html.H2("""__init__.py"""), 
html.Br(), html.Div([
	html.H3("""Developer notes:"""),
	html.H3("""Some suggestions on what could be done here:"""),
	html.Li(""" Prettify layout and user interface."""),
	html.Li(""" Implement the interface to allow the user to create their own KPIs."""),
	html.Li(""" Work on the DashboardMaker (i.e. dash_rnd) or 3D graphs."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

])



layouts["/home/kmourat/GitHub/EDA_miner/EDA_miner/visualization/chart_maker"] = html.Div([
html.H2("""chart_maker.py"""), 
html.Br(), html.Div([
	html.P("""This module defines the available graphs and creates the interface for the 2D dashboard."""),
	html.P(""""""),
	html.H3("""Global Variables:"""),
	html.Li(""" Sidebar: To be used for creating side-menus."""),
	html.P(""""""),
	html.H3("""Functions:"""),
	html.Li(""" Exploration_Options: Generate the layout of the dashboard."""),
	html.Li(""" make_trace: Create a plotly trace (plot element)."""),
	html.Li(""" make_trace_menu: Helper function to create modals and trace menus."""),
	html.P(""""""),
	html.H3("""Dash callbacks:"""),
	html.Li(""" plot: Plot the graph according to user choices."""),
	html.Li(""" render_variable_choices: Update menu of dcc components for the user                                to choose plotting options."""),
	html.Li(""" toggle_modal: Open/close the modal for choosing a graph type, per trace."""),
	html.Li(""" update_graph_choice: Update the value (plot choice) of the respective                            button and its label."""),
	html.Li(""" dummy_add_trace: Show ("add") or hide ("remove") traces windows."""),
	html.Li(""" toggle_modal: Notify when a graph is exported."""),
	html.P(""""""),
	html.H3("""Notes to others:"""),
	html.P("""You should only write code here with caution. You can use this module to add new buttons, input, or other interface-related, element, or maybe a new type of graph (in which case implement     it in `graphs.graphs2d.py`)."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""make_trace_menu(n): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Helper function to create modals and trace menus."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""n (int): The number/id of trace menu."""),
	html.P(""""""),
	html.H3("""Notes:"""),
	html.P("""Each trace needs a modal with buttons, a menu for choices,         and a callback to update the graph (probably with a "plot" button)."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""Exploration_Options(options): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Generate the layout of the dashboard."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""options (list(dict)): Available datasets as options for `dcc.Dropdown`."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""A Dash element or list of elements."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""toggle_modal(n1, n2, *rest): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Open/close the modal for choosing a graph type, per trace."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""n1 (int): Number of button clicks, graph selection button."""),
	html.P("""n2 (int): Number of button clicks, close menu button."""),
	html.P("""*rest (list(int)): Number of button clicks, for all graph types                                for all traces."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""bool: Whether to open or close the modal."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""update_graph_choice(*inputs): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Update the value (plot choice) of the respective button and its label."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""*inputs: The different plots (icons) for all shown/hidden traces                      for every graph type (total: max_traces * graph_types)."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""list(str): The label and value of the various buttons, per                        trace menu."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""render_variable_choices(dataset_choice): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Update menu of dcc components for the user to choose plotting options."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""dataset_choice (str): Name of the dataset."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""list(list(dict)): Variable options passed to `dcc.Dropdown`."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""dummy_add_trace(add_trace, remove_trace, n_children): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Show ("add") or hide ("remove") traces windows."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""add_trace (int): Number of button clicks."""),
	html.P("""remove_trace (int): Number of button clicks."""),
	html.P("""n_children (int): Number of traces currently showing."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""list(dict): The styles (i.e. shown/hidden) of the trace menus."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""plot(*params): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Plot the graph according to user choices."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""*params (list): Number of traces, the choices of graph types, the choices of x variables, the choices of y variables,                         and the dataset choice."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""dict: The figure to be plotted."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""make_trace(graph_choice, xvar, yvar, zvar=None, df=None): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Create a plotly trace (plot element)."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""graph_choice (str): The type of graph to create."""),
	html.P("""xvar (str): `x-axis` of the graph."""),
	html.P("""yvar (str): `y-axis`."""),
	html.P("""zvar (str): `z-axis`, if applicable."""),
	html.P("""df (`pd.DataFrame`): The data to plot."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""list(`plotly.go.*`): Plotly traces."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

])



layouts["/home/kmourat/GitHub/EDA_miner/EDA_miner/visualization/text_viz"] = html.Div([
html.H2("""text_viz.py"""), 
html.Br(), html.Div([
	html.P("""This module is about visualizing text data."""),
	html.P(""""""),
	html.H3("""Global Variables:"""),
	html.Li(""" Sidebar: To be used for creating side-menus."""),
	html.P(""""""),
	html.H3("""Functions:"""),
	html.Li(""" TextViz_Options: Generate the layout of the dashboard."""),
	html.P(""""""),
	html.H3("""Dash callbacks:"""),
	html.Li(""" plot_graph_text: Currently only word cloud visualizations are                        supported, from given text."""),
	html.P(""""""),
	html.H3("""Notes to others:"""),
	html.P("""Contributions are encouraged here. Main functionality is still lacking in this part. You can use this module to add new buttons, input, or other interface-related, element, or maybe a new type of text visualizations (in which case implement it in a new file `graphs.textviz.py`). Like with other modules, working on exporting network graphs is encouraged. Finally, adding new visualization types is very welcome as well, but avoid loading huge word vectors files     at this stage of development."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""TextViz_Options(): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Generate the layout of the dashboard."""),
	html.P(""""""),
	html.H3("""Optional Args:"""),
	html.P("""options (list(dict)): Not relevant; here only for API compatibility."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""A Dash element or list of elements."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""plot_graph_text(n_clicks, text): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Currently only word cloud visualizations are supported,"""),
	html.P("""from given text."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""n_clicks (int): Number of button clicks."""),
	html.P("""text (str): User-provided text used to create a word cloud."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""str: the image encoded appropriately to be set as the 'src'              value of the `img` element"""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

])



layouts["/home/kmourat/GitHub/EDA_miner/EDA_miner/visualization/networks"] = html.Div([
html.H2("""networks.py"""), 
html.Br(), html.Div([
	html.P("""This module is about viewing network data."""),
	html.P(""""""),
	html.H3("""Global Variables:"""),
	html.Li(""" Sidebar: To be used for creating side-menus."""),
	html.P(""""""),
	html.H3("""Functions:"""),
	html.Li(""" Network_Options: Generate the layout of the dashboard."""),
	html.P(""""""),
	html.H3("""Dash callbacks:"""),
	html.Li(""" render_variable_choices_network: Create a menu of dcc components for the user to choose plotting                                        options."""),
	html.Li(""" plot_network: Plot the network graph according to user choices."""),
	html.P(""""""),
	html.H3("""Notes to others:"""),
	html.P("""Contributions are encouraged here, although you should consider starting with another part if you're new to dash or this project. Main functionality is still lacking in this part. You can use this module to add new buttons, input, or other interface-related, element, or maybe a new type of graph (in which case implement it in a new file `graphs.networks.py`). Like with other modules,     working on exporting network graphs is encouraged."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""Network_Options(options): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Generate the layout of the dashboard."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""options (list(dict)): Available datasets as options for `dcc.Dropdown`."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""A Dash element or list of elements."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""render_variable_choices_network(dataset_choice): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Create a menu of dcc components for the user to choose         plotting options."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""dataset_choice (str): Name of the dataset."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""list(list(dict)): Key-value pairs to be input as                           `dcc.Dropdown` options."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""plot_network(in_node, out_node, layout_choice, dataset_choice): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Plot the network graph according to user choices."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""in_node (str): Column name containing the values of                       nodes from where links start."""),
	html.P("""out_node (str): Column name for nodes where links end."""),
	html.P("""layout_choice (str): One of the layouts available in                              Cytoscape."""),
	html.P("""dataset_choice (str): Name of dataset."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""[list(dict), dict]: A list of elements (dicts for Cytoscape)                             and the layout for the graph."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

])



layouts["/home/kmourat/GitHub/EDA_miner/EDA_miner/visualization/maps"] = html.Div([
html.H2("""maps.py"""), 
html.Br(), html.Div([
	html.P("""This module handles map plotting. Currently only 3 types of map types are supported (aggregated choropleth, geo-scatterplot, and lines on map)."""),
	html.P(""""""),
	html.H3("""Global Variables:"""),
	html.Li(""" Sidebar: To be used for creating side-menus."""),
	html.P(""""""),
	html.H3("""Functions:"""),
	html.Li(""" Map_Options: Generate the layout of the dashboard."""),
	html.Li(""" country2code: It takes a string and tries to convert it to a country                     code by trying out various encodings."""),
	html.P(""""""),
	html.H3("""Dash callbacks:"""),
	html.Li(""" render_variable_choices_maps: Create a menu of dcc components for                                     the user to choose plotting options."""),
	html.Li(""" show_hide_aggregator_dropdown: Disable some dropdowns. Some maps do                                      not handle all the fields."""),
	html.Li(""" plot_map: Plot the map according to user choices."""),
	html.P(""""""),
	html.H3("""TODO:"""),
	html.P("""Implement https://plot.ly/python/choropleth-maps/#choropleth-inset-map"""),
	html.H3("""TODO:"""),
	html.P("""Add text/annotations to the various maps."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""Map_Options(options): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Generate the layout of the dashboard."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""options (list(dict)): Available datasets as options for `dcc.Dropdown`."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""A Dash element or list of elements."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""render_variable_choices_maps(dataset_choice): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Create a menu of dcc components for the user to choose     plotting options."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""dataset_choice (str): Name of the dataset."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""list(list(dict)): Key-value pairs to be input as                           `dcc.Dropdown` options."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""country2code(value): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Country(alpha_2='DE', alpha_3='DEU', name='Germany', numeric='276',"""),
	html.P("""official_name='Federal Republic of Germany')"""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""show_hide_aggregator_dropdown(map_type): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Disable some dropdowns. Some maps do not handle all the fields."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""map_type (str): The type of map."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""list(bool): What fields are to be disabled."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""plot_map(lat_var, lon_var, country, z_var, map_type, aggregator_type, """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Plot the map according to user choices."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""lat_var (str): Column name for latitude."""),
	html.P("""lon_var (str): Column name for latitude."""),
	html.P("""country (str): Column name for the country. Accepted values include 3-letter country codes and full names                        or anything else pycountry can decode."""),
	html.P("""z_var (str): Column name for choropleth colors."""),
	html.P("""map_type (str): Type of math, one of three choices: Simple or                         Aggregated Choropleth, or Lines on map."""),
	html.P("""aggregator_type (str): Type of aggregation to perform on the                                data (e.g. mean, max)."""),
	html.P("""dest_lat (str): Column name for destination latitude, if drawing                         lines on map chart."""),
	html.P("""dest_long (str): Column name for destination longitude, if drawing                         lines on map chart."""),
	html.P("""colorscale (str): Colorscale for the choropleth, one of several                           as defined in plotly."""),
	html.P("""projection_type (str): Projection type, one of several as                                defined by plotly."""),
	html.P("""dataset_choice_maps (str): Name of dataset."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""dict: The figure to draw."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

])



layouts["/home/kmourat/GitHub/EDA_miner/EDA_miner/visualization/graphs/kpis"] = html.Div([
html.H2("""kpis.py"""), 
html.Br(), html.Div([
	html.P("""This module collects functions and utilities for KPI visualization but may also be used to add other options and core implementation logic."""),
	html.P(""""""),
	html.H3("""Functions:"""),
	html.Li(""" baseline_graph: Create a baseline graph: a lineplot for the                       timeseries and its baseline, and a barchart."""),
	html.Li(""" baseline: Calculate the baseline for a time series."""),
	html.P(""""""),
	html.H3("""Notes to others:"""),
	html.P("""Feel free to write code here either to improve current or to add new functionality. This part is in need of both customization and     presets."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""baseline(values, min_max="min", deg=7, ema_window=7, roll_window=7, """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Calculate the baseline for a time series."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.H3("""values (iterable(int)):"""),
	html.P("""min_max (str): Whether to calculate an upper or lower baseline."""),
	html.P("""deg (int): The degree of the polynomial fitting."""),
	html.P("""ema_window (int): Window for the exponential moving average."""),
	html.P("""roll_window (int): Window for the simple moving average."""),
	html.P("""max_it (int): Number of iterations for `peakutils.baseline`."""),
	html.P("""tol (float): Least amount of change before termination of fitting                      in `peakutils.baseline`."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""np.array: the baseline."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""baseline_graph(df, xvars, yvars, secondary_yvars): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Create a baseline graph: a lineplot for the timeseries and     its baseline, and a barchart."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""df (`pd.DataFrame`): The data."""),
	html.P("""xvars (str): Column of `df`; `x-axis`."""),
	html.P("""yvars (str or list(str)): Column(s) of `df`; lineplot(s)."""),
	html.P("""secondary_yvars (str):  Column of `df`; bar-chart."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""list: Plotly traces."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

])



layouts["/home/kmourat/GitHub/EDA_miner/EDA_miner/visualization/graphs/utils"] = html.Div([
html.H2("""utils.py"""), 
html.Br(), html.Div([
	html.P("""Utilities for the visualization app. This file might later be merged with another; it is still in active development."""),
	html.P(""""""),
	html.H3("""Functions:"""),
	html.Li(""" create_button: Create an image-button for the selected graph type."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""create_button(graph_type, graph_label, n): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Create an image-button for the selected graph type."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""graph_type (str): The type of graph, and value of the button. See                           graphs2d_choices for options."""),
	html.P("""graph_label (str): The label displayed on the button."""),
	html.P("""n (int): The number/id of the button (needed when creating buttons                  per trace)."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""A list of Dash elements."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

])



layouts["/home/kmourat/GitHub/EDA_miner/EDA_miner/visualization/graphs/__init__"] = html.Div([
html.H2("""__init__.py"""), 
html.Br(), html.Div([
	html.H3("""Developer notes:"""),
	html.H3("""Some suggestions on what could be done here:"""),
	html.Li(""" Define more PDF report layouts (see also `layouts.py`)."""),
	html.Li(""" Add more graph types in any of the categories (but avoid word           vector visualizations)."""),
	html.Li(""" Add additional functionality in KPIs."""),
	html.Li(""" Improve baseline graph and/or function."""),
	html.Li(""" Improve network visualizations."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

])



layouts["/home/kmourat/GitHub/EDA_miner/EDA_miner/visualization/graphs/graphs2d"] = html.Div([
html.H2("""graphs2d.py"""), 
html.Br(), html.Div([
	html.P("""This module contains the implementations of graphing functions. I skipped adding docstrings for every function since most of them are one-liners anyway and should be pretty obvious."""),
	html.P(""""""),
	html.H3("""Functions:"""),
	html.Li(""" scatterplot: Create a 2D scatterplot."""),
	html.Li(""" line_chart: Create a lineplot."""),
	html.Li(""" bubble_chart: Create a bubble chart."""),
	html.Li(""" bar: Create a bar chart."""),
	html.Li(""" filledarea: Create a lineplot with filled areas."""),
	html.Li(""" errorbar: Create a lineplot with error bars (currently fixed)."""),
	html.Li(""" histogram: Create a histogram."""),
	html.Li(""" heatmap: Create a heatmap of column correlations."""),
	html.Li(""" density2d: Create a heatmap."""),
	html.Li(""" pie: Create a pie chart."""),
	html.Li(""" pairplot: Create a grid of plots with matplotlib."""),
	html.P(""""""),
	html.H3("""Notes to others:"""),
	html.P("""Feel free to write code here either to improve current or to add new functionality. Also feel free to add or tamper with styles     and/or helper functions."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""_simple_scatter(x, y, **kwargs): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Internal function used to create a lot of other plots."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""scatterplot(x, y, z=None, **kwargs): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Create a 2D scatterplot. Parameter `z` is for a unified API."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""x (iterable): Values for x-axis."""),
	html.P("""y (iterable): Values for y-axis."""),
	html.P("""**params: Any other keyword argument passed to `go.Scatter`."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""`go.Scatter`"""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""line_chart(x, y, z=None, **kwargs): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Create a lineplot. Parameter `z` is for a unified API."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""x (iterable): Values for x-axis."""),
	html.P("""y (iterable): Values for y-axis."""),
	html.P("""**kwargs: Any other keyword argument passed to `go.Scatter`."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""`go.Scatter`"""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""bubble_chart(x, y, size, z=None, **kwargs): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Create a bubble chart. Parameter `z` is for a unified API."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""x (iterable): Values for x-axis."""),
	html.P("""y (iterable): Values for y-axis."""),
	html.P("""size (iterable): Sized of bubbles."""),
	html.P("""**kwargs: Any other keyword argument passed to `go.Scatter`."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""`go.Scatter`"""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""bar(x, y, z=None, **kwargs): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Create a bar chart. Parameter `z` is for a unified API."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""x (iterable): Values for x-axis."""),
	html.P("""y (iterable): Values for y-axis."""),
	html.P("""**kwargs: Any other keyword argument passed to `go.Bar`."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""`go.Bar`"""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""filledarea(x, y, z=None, **kwargs): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Create a lineplot with filled areas. Parameter `z` is for a unified API."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""x (iterable): Values for x-axis."""),
	html.P("""y (iterable): Values for y-axis."""),
	html.P("""**kwargs: Any other keyword argument passed to `go.Scatter`."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""`go.Scatter`"""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""errorbar(x, y, z=None, **kwargs): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Create a lineplot with error bars (currently fixed). Parameter `z` is     for a unified API."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""x (iterable): Values for x-axis."""),
	html.P("""y (iterable): Values for y-axis."""),
	html.P("""**kwargs: Any other keyword argument passed to `go.Scatter`."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""`go.Scatter`"""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""histogram(x, y=None, z=None, **kwargs): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Create a histogram. Parameters `y` and `z` are for a unified API."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""x (iterable): Values for the histogram."""),
	html.P("""y: Not applicable."""),
	html.P("""z: Not applicable."""),
	html.P("""**kwargs: Any other keyword argument passed to `go.Histogram`."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""`go.Histogram`"""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""heatmap(x, y, z=None, **kwargs): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Create a histogram. Parameter `z` is for a unified API."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""x (iterable): Values for x-axis."""),
	html.P("""y (iterable): Values for y-axis."""),
	html.P("""z: Not applicable."""),
	html.P("""**kwargs: Any other keyword argument passed to `go.Histogram`."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""`go.Heatmap`"""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""density2d(x, y, z=None, **kwargs): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Create a histogram. Parameter `z` is for a unified API."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""x (iterable): Values for the density x-axis."""),
	html.P("""y (iterable): Values for the density y-axis."""),
	html.P("""z: Not applicable."""),
	html.P("""**kwargs: Any other keyword argument passed to `go.Histogram2dContour`."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""list[`go.Scatter`, `go.Histogram2dContour`]"""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""pie(x, y, z=None, **kwargs): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Create a pie chart. Parameter `z` is for a unified API."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""x (iterable): The labels for the pie-chart regions."""),
	html.P("""y (iterable): The values."""),
	html.P("""z: Not applicable."""),
	html.P("""**kwargs: Any other keyword argument passed to `go.Histogram2dContour`."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""`go.Pie`"""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""pairplot(x, y=None, z=None, **kwargs): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Create a grid of plots with matplotlib. Each row/col represents one column from the dataframe. For the main diagonal histograms are     plotted, and for everywhere else scatterplots."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""x (`pd.DataFrame`): The dataset."""),
	html.P("""y: Not applicable."""),
	html.P("""z: Not applicable."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""A plotly figure."""),
	html.P(""""""),
	html.H3("""Implementation details:"""),
	html.P("""Clipping is needed because the histogram may be a float and floats often have rounding errors (here the negative         throws a plotly error."""),
	html.P(""""""),
	html.H3("""The first two parameters returned by `ax.hist` are two arrays, but the third causes the problem. It is a collection of patches,         which need to be updated. Example of what that looks like:"""),
	html.P("""`Rectangle(xy=(4.3, 0), width=0.36, height=9, angle=0)`"""),
	html.P(""""""),
	html.P("""I don't know why but it seems it ONLY accepts the first patch to be changed. When I tried looping over all of them it threw         the same error."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""scatterplot3d(x, y, z, **kwargs): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Create a 3D scatterplot."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""x  (iterable): `x-axis` data."""),
	html.P("""y  (iterable): `y-axis` data."""),
	html.P("""z  (iterable): `z-axis` data."""),
	html.P("""**kwargs: Anything accepted by `plotly.graph_objs.Scatter3d`."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""list: Plotly traces."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

])



layouts["/home/kmourat/GitHub/EDA_miner/EDA_miner/visualization/graphs/textviz"] = html.Div([
html.H2("""textviz.py"""), 
html.Br(), html.Div([
	html.P("""This module collects functions and utilities for text visualizations."""),
	html.P(""""""),
	html.H3("""Functions:"""),
	html.Li(""" create_wordcloud: Generate a wordcloud and save it to a file."""),
	html.P(""""""),
	html.H3("""Notes to others:"""),
	html.P("""Feel free to write code here either to improve current or to add new functionality. Avoid word vectors visualizations at this stage     of development as it will simply increase (re)load times for the app."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""create_wordcloud(text, user_id, *, background_color="white", """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Generate a wordcloud and save it to a file."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""text (str): Raw text for the word cloud."""),
	html.P("""user_id (str): Session/user id. Needed to save the image."""),
	html.P("""background_color (str):  Color as accepted by wordcloud / matplotlib."""),
	html.P("""additional_stopwords (list(str)): Stopwords to remove along                                           with the predefined ones."""),
	html.P("""max_words (int): Max number of words to include in the wordcloud."""),
	html.P("""save (bool): Whether to save the figure. Currently unimportant."""),
	html.P("""ret (bool): Whether to return a value. Currently unimportant."""),
	html.P("""**kwargs: Anything that `wordcloud.WordCloud` accepts."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""None"""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

])



layouts["/home/kmourat/GitHub/EDA_miner/EDA_miner/modeling/server"] = html.Div([
html.H2("""server.py"""), 
html.Br(), html.Div([
	html.P("""This module is only here because of the Dash app spanning multiple files. General configurations of the underlying app and server go here as well."""),
	html.P(""""""),
	html.H3("""Global Variables:"""),
	html.Li(""" app: The Dash server, imported everywhere that a dash callback            needs to be defined."""),
	html.Li(""" r: The connection to Redis."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

])



layouts["/home/kmourat/GitHub/EDA_miner/EDA_miner/modeling/styles"] = html.Div([
html.H2("""styles.py"""), 
html.Br(), html.Div([
	html.P("""This module is meant as a collection of styles that cannot be defined in the CSS (e.g. due to JS/Dash libraries' rendered elements not being viewable in inspection, or some overriding)."""),
	html.P(""""""),
	html.H3("""Available styles:"""),
	html.Li(""" cyto_stylesheet: The style used for the Model Builder, and will probably also be used for other cytoscape                        visualizations."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

])



layouts["/home/kmourat/GitHub/EDA_miner/EDA_miner/modeling/single_model"] = html.Div([
html.H2("""single_model.py"""), 
html.Br(), html.Div([
	html.P("""This module defines the interface for fitting simple models for the three main machine learning tasks (regression, classification, and clustering. It also reports fitting metrics and a graph."""),
	html.P(""""""),
	html.H3("""Functions:"""),
	html.Li(""" single_model_options: Generate the layout of the dashboard."""),
	html.P(""""""),
	html.H3("""Dash callbacks:"""),
	html.Li(""" render_choices: Create a menu for fitting options, depending of                       the problem type."""),
	html.Li(""" fit_model: Take user choices and, if all are present, fit the                  appropriate model."""),
	html.Li(""" render_report: Get the results (graph and text metrics) and show them."""),
	html.P(""""""),
	html.H3("""Notes to others:"""),
	html.P("""Feel free to experiment as much as you like here, although you     probably want to write code elsewhere."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""single_model_options(options): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Generate the layout of the dashboard."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""options (list(dict)): Available datasets as options for `dcc.Dropdown`."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""A Dash element or list of elements."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""render_report(selected_tab, results_metrics, results_visualizations): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Get the results (graph and text metrics) and show them. This is done in two steps instead of one because dbc.Tabs does not size     the `dcc.Graph` correctly."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""selected_tab (str): The type of report metrics to show."""),
	html.P("""results_metrics (Dash elements): The elements showing text metrics."""),
	html.P("""results_visualizations (Dash elements): The elements showing graphs."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""A Dash element or list of elements."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""render_choices(problem_type, dataset_choice): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Create a menu for fitting options, depending of the problem type. It     returns dropdowns with algorithm choices."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""problem_type (str): One of: regression, classification, clustering."""),
	html.P("""dataset_choice (str): Name of the dataset."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""A Dash element or list of elements."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""fit_model(xvars, yvars, algo_choice, dataset_choice, problem_type): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Take user choices and, if all are present, fit the appropriate model. The results of fitting are given to hidden divs. When the user uses     the tab menu then the appropriate menu is rendered."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""xvars (list(str)): predictor variables."""),
	html.P("""yvars (str): target variable."""),
	html.P("""algo_choice (str): The choice of algorithm type."""),
	html.P("""dataset_choice (str): Name of the dataset."""),
	html.P("""problem_type (str): The type of learning problem."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""list, dict: Dash element(s) with the results of model fitting,"""),
	html.P("""and parameters for plotting a graph."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

])



layouts["/home/kmourat/GitHub/EDA_miner/EDA_miner/modeling/app"] = html.Div([
html.H2("""app.py"""), 
html.Br(), html.Div([
	html.P("""This module takes care of the menu and choices provided when the "Analyze & Predict" high-level tab is selected."""),
	html.P(""""""),
	html.H3("""Dash callbacks:"""),
	html.Li(""" tab_subpages: Given the low-level tab choice, render the                     appropriate view."""),
	html.Li(""" render_sidemenu: Render the menu in the side-navbar."""),
	html.P(""""""),
	html.H3("""Notes to others:"""),
	html.P("""You should probably not write code here, unless you are defining a new level-2 tab. Here you can find functionality to define or train ML / NN models. Implementations go to their own modules     down the package hierarchy, in `apps.analyze`."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""render_sidemenu(tab): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Render the menu in the side-navbar."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""tab (str): The tab the user is currently on."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""A Dash element or list of elements."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""tab_subpages(tab): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Given the low-level tab choice, render the appropriate view."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""tab (str): The tab the user is currently on."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""A Dash element or list of elements."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

])



layouts["/home/kmourat/GitHub/EDA_miner/EDA_miner/modeling/__init__"] = html.Div([
html.H2("""__init__.py"""), 
html.Br(), html.Div([
	html.H3("""Developer notes:"""),
	html.H3("""Some suggestions on what could be done:"""),
	html.Li(""" Better reporting on fitting results."""),
	html.Li(""" Download a model."""),
	html.Li(""" Predict a test set."""),
	html.Li(""" Prettier interfaces."""),
	html.Li(""" Implement Econometrics functionality."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

])



layouts["/home/kmourat/GitHub/EDA_miner/EDA_miner/modeling/Pipelines"] = html.Div([
html.H2("""Pipelines.py"""), 
html.Br(), html.Div([
	html.P("""This module defines the interface for fitting (pre)defined pipelines."""),
	html.P(""""""),
	html.H3("""Functions:"""),
	html.Li(""" Pipeline_Options: Generate the layout of the dashboard."""),
	html.P(""""""),
	html.H3("""Dash callbacks:"""),
	html.Li(""" render_variable_choices_pipeline: Create a menu of dcc components for the user to choose fitting                                         options."""),
	html.Li(""" fit_pipeline_model: Fits any pipelines defined."""),
	html.P(""""""),
	html.H3("""Notes to others:"""),
	html.P("""You should probably not write code here, UNLESS reworking the interface."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""Pipeline_Options(options): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Generate the layout of the dashboard."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""options (list(dict)): Available datasets as options for `dcc.Dropdown`."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""A Dash element or list of elements."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""render_variable_choices_pipeline(algo_choice_pipeline): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Create a menu of dcc components to select pipeline and variables."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""algo_choice_pipeline (str): Choice among (pre)defined pipelines."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""list: Dash elements."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""fit_pipeline_model(xvars, yvars, fit_model, algo_choice_pipeline): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Take user choices and, if all are present, fit the appropriate model."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""xvars (list(str)): predictor variables."""),
	html.P("""yvars (str): target variable."""),
	html.P("""algo_choice_pipeline (str): Choice among (pre)defined pipelines."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""list: Dash element(s) with the results of model fitting."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

])



layouts["/home/kmourat/GitHub/EDA_miner/EDA_miner/modeling/Model_Builder"] = html.Div([
html.H2("""Model_Builder.py"""), 
html.Br(), html.Div([
	html.P("""This module will be used to graphically create models. RapidMiner, Weka, Orange, etc, ain't got sh!t on us :)"""),
	html.P(""""""),
	html.P("""You should probably not write code here, UNLESS you know what you're doing."""),
	html.P(""""""),
	html.H3("""Dash callbacks:"""),
	html.Li(""" update_radio_buttons_modify_params: List the available options for                                           the selected node and parameter."""),
	html.Li(""" modify_graph: Handle everything about the model builder."""),
	html.Li(""" render_deletion_menu: Update the dropdown that lists the nodes                             available for deletion."""),
	html.Li(""" add_node_menu_toggle: Show/hide the menu for adding new nodes."""),
	html.P(""""""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""add_node_menu_toggle(n_clicks): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Show/hide the menu for adding new nodes."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""n_clicks (int): Number of button clicks."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""dict: CSS style."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""modify_graph(remove_clicked_time, connect_selected_time, """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Handle everything about the model builder. One callback to rule them all."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""remove_clicked_time (float): Time that the "remove node" button                                      was clicked."""),
	html.P("""connect_selected_time (float): Same, but for "connect nodes"."""),
	html.P("""modify_node_time (float): Same, but for "modify node"."""),
	html.P("""load_prebuilt_time (float): Same, but for "load prebuild model"."""),
	html.P("""*add_nodes (various): Times a "add_*" node was clicked, and all                               the states variables shown above."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""list(dict): The elements for the Cytoscape graph."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""update_radio_buttons_modify_params(value, selected): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""List the available options for the selected node and parameter."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""value (str): The parameter to be modified."""),
	html.P("""selected (dict): The node selected by the user."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""A `dcc.RadioItems` element with the available choices for the         selected parameter."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""render_deletion_menu(elements): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Update the dropdown that lists the nodes available for deletion."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""elements (list(dict)): The cytoscape elements."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""list(dict): Options for the `delete_options` dropdown."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

])



layouts["/home/kmourat/GitHub/EDA_miner/EDA_miner/modeling/models/pipeline_classes"] = html.Div([
html.H2("""pipeline_classes.py"""), 
html.Br(), html.Div([
	html.P("""This module collects every model class, including input and transformers."""),
	html.P(""""""),
	html.H3("""Notes to others:"""),
	html.P("""Feel free to tamper with anything or add your own models and classes. Everything should implement an sklearn-like API providing a fit and (more importantly) a transform method. It should also have a `modifiable_params` dictionary with the names of attributes that can be modified and a list of possible values (keep them limited, for now). Input classes should subclass `GenericInput`. If you add new classes     remember to modify `ml_options` in `graph_structures.py`."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""Input classes should subclass `GenericInput`. If you add new classes \ """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""======== Custom classes ========"""),
	html.P(""""""),
	html.P("""All custom classes should subclass these ones."""),
	html.P("""This is done for checks down the line that"""),
	html.P("""determine properties of nodes of the Graph"""),
	html.P("""which in turn is useful for selecting dataset"""),
	html.P("""and being able to create custom features or"""),
	html.P("""handle outputs"""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""BaseInput(BaseEstimator, TransformerMixin): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Base class for ALL input nodes. Important for pipeline creation. If you define your own input class you MUST subclass this at least indirectly. For now, use GenericInput if you are dealing with files     or dataframes, else use directly."""),
	html.P(""""""),
	html.P("""This may become an abstract base class, or it may be discarded in     favor of GenericInput."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""GenericInput(BaseInput): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Base class for dataset/file loaders."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""InputFile(GenericInput): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""An input node used for selecting a user-uploaded dataset."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""TwitterAPI(GenericInput): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""An input node used for working on Twitter data."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""FeatureMaker(BaseEstimator, TransformerMixin): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""A node that helps the user create combinations and transformations of features by selecting columns from the input dataset and writing     a mathematical function as text, using whatever is available to sympy."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""func_name (function): User-defined function."""),
	html.P("""cols (list(str)): Columns used by the transformer."""),
	html.P("""dataset_choice (str): Choice of dataset."""),
	html.P("""user_id: User/session id."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""predict(self, X): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""======== Prebuilt classes ========"""),
	html.P(""""""),
	html.P("""For EVERY model that is expected to have parametrization"""),
	html.P("""you are expected to give its class a `modifiable_params`"""),
	html.P("""dict with keys being the function argument and values the"""),
	html.P("""allowed set of values (make it limited, i.e. few choices)"""),
	html.P("""Also, the first is assumed to be the default value which"""),
	html.P("""will be passed to the model upon the creation of pipelines."""),
	html.P("""And of course it must have `fit` and transform methods."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""you are expected to give its a `modifiable_params` """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""======== Transformers ========"""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""you are expected to give its a `modifiable_params` """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""======== Regression ========"""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""you are expected to give its a `modifiable_params` """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""======== Classification ========"""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""you are expected to give its a `modifiable_params` """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""======== Clustering ========"""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

])



layouts["/home/kmourat/GitHub/EDA_miner/EDA_miner/modeling/models/__init__"] = html.Div([
html.H2("""__init__.py"""), 
html.Br(), html.Div([
	html.H3("""Developer notes:"""),
	html.H3("""Some suggestions on what could be done:"""),
	html.Li(""" Improve handling of pipeline traversal and creation."""),
	html.Li(""" Add new classes for the pipelines (inputs, transformers,         data cleaners, models)."""),
	html.Li(""" Improve handling of data / use better data structures."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

])



layouts["/home/kmourat/GitHub/EDA_miner/EDA_miner/modeling/models/graph_structures"] = html.Div([
html.H2("""graph_structures.py"""), 
html.Br(), html.Div([
	html.P("""This module collects function to traverse the ModelBuilder graph."""),
	html.P(""""""),
	html.H3("""Functions:"""),
	html.Li(""" create_pipelines: Create pipelines from cytoscape elements and a                         dict that maps a node type to relevant parameters."""),
	html.H3("""- find_pipeline_input:"""),
	html.P(""""""),
	html.H3("""Classes:"""),
	html.Li(""" Node: A class to hold data for the nodes. Validation and advanced             functionality may be added later."""),
	html.P(""""""),
	html.H3("""Global variables:"""),
	html.Li(""" ml_options (list(dict)): The available sklearn-like classes for use                                with the ModelBuilder."""),
	html.Li(""" node_options (dict): Reverse mapping of ml_options."""),
	html.Li(""" orders (dict): The vertical ordering (position) of groups of nodes."""),
	html.P(""""""),
	html.H3("""Notes to others:"""),
	html.P("""Feel free to add or modify stuff here, but be cautious. You probably need experience with graphs and/or trees and traversal algorithms.     The current implementation (unless I'm mistaken) are Breadth-First."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""Node: """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""A class to hold data for the nodes. Validation and advanced     functionality may be added later."""),
	html.P(""""""),
	html.P("""Create the node either by supplying `options` or `node_type` and     a `note_id`."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""options (dict): A cytoscape element."""),
	html.P("""node_type (str): One of the keys of node_options."""),
	html.P("""node_id (str): Unique node identifier."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""NodeCollection: """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""A collection of nodes with some added functionality for rendering them."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""nodes (list(dict)): A list of Cytoscape elements."""),
	html.P("""graph (`Graph`): The parent instance."""),
	html.P(""""""),
	html.H3("""Attributes:"""),
	html.P("""parent_nodes (list(dict)): Cytoscape elements that function as                                    parent/group nodes."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""add_node(self, node_type): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Add a new node given a node_type. Generate the ID based on         the previous max for ID for the selected node type."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""node_type(str): One of the keys of node_options."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""None"""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""remove_node(self, node_id): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Remove a node and its edges."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""node_id (str): ID of the node to be removed."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""None"""),
	html.P(""""""),
	html.H3("""Notes on implementation:"""),
	html.P("""Consider whether connecting the nodes that were connected to             the removed node."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""EdgeCollection: """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""A collection of edges with some added functionality for rendering them."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""edges (list(dict)): A list of Cytoscape elements."""),
	html.P("""graph (`Graph`): The parent instance."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""add_edges(self, selected): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Add edges between the selected nodes."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""selected (list(dict)): A list of Cytoscape elements."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""None"""),
	html.P(""""""),
	html.H3("""Notes on implementation:"""),
	html.P("""Currently, edges take their direction according to the order in which the nodes where clicked, not allowing             going back but allowing connections within the same level."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""Graph: """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""A Graph to hold collections of nodes and edges and perform functions     on them."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""elems (list(dict)): A list of Cytoscape elements."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""render_graph(self): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Calculates positions for all nodes in the graph and render it."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""list(dict): A list of Cytoscape elements."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""GraphUtils: """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""To be used for default layouts. This definitely needs a better implementation to be able to handle more advanced pipelines, and/or     provide better interface."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""steps (list(tuples): Pipeline steps in the following format:                              (order, node_type, description)."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

])



layouts["/home/kmourat/GitHub/EDA_miner/EDA_miner/modeling/models/pipeline_creator"] = html.Div([
html.H2("""pipeline_creator.py"""), 
html.Br(), html.Div([
	html.P("""This module collects function to traverse the ModelBuilder graph."""),
	html.P(""""""),
	html.H3("""Functions:"""),
	html.Li(""" create_pipelines: Create pipelines from cytoscape elements and a                         dict that maps a node type to relevant parameters."""),
	html.Li(""" find_pipeline_node: Given a goal creates a function that searches a pipeline for nodes of that type (or its subclasses). Essentially goes the reverse way                           of `create_pipelines`."""),
	html.Li(""" find_input_node: Find the input node of a pipeline containing                        a `FeatureMaker`."""),
	html.P(""""""),
	html.H3("""Notes to others:"""),
	html.P("""Feel free to add or modify stuff here, but be cautious. You probably need experience with graphs and/or trees and traversal algorithms.     The current implementation (unless I'm mistaken) are Breadth-First."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""create_pipelines(data, node_options): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Create pipelines from cytoscape elements and a dict that maps a node     type to relevant parameters."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""data (list(dict)): Cytoscape elements."""),
	html.P("""node_options (dict): Parameters to be passed at the classes as                              they are instantiated for the pipeline(s)."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""list, list: The pipelines and the terminal nodes."""),
	html.P(""""""),
	html.H3("""Notes on implementation:"""),
	html.P("""This uses networkx for easier traversal. Feel free to implement         your own travel if you want to."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""find_pipeline_node(GOAL): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Given a goal creates a function that searches a pipeline for nodes of that type (or its subclasses). Essentially goes the reverse way of     `create_pipelines`."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""GOAL (sklearn-like class): Stopping criteria / node for the recursion."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""The node of type `GOAL`, if found, else `None`."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

html.Br(), html.H3("""find_input_node(elems): """, style={"backgroundColor": "#AAA", "display": "inline"}), 
html.Div([
	html.P("""Find the input node of a pipeline containing a FeatureMaker. This is currently only used for FeatureMaker and will probably be changed later     on. Use `find_pipeline_node(node_class)(pipe)` for other use-cases."""),
	html.P(""""""),
	html.H3("""Args:"""),
	html.P("""elems (list(dict)): Cytoscape elements."""),
	html.P(""""""),
	html.H3("""Returns:"""),
	html.P("""pipeline_classes.BaseInput: The input node of the pipeline."""),
], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),

])
