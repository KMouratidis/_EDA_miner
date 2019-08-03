from werkzeug.wsgi import DispatcherMiddleware

from flask_app import flask_app, login_manager, data_app, viz_app, model_app

# We must give each sub-app the same base html
# with open("templates/base_dash.html") as f:
#     dash_base_html = f.read()

from templates import base_dash

data_app.index_string = base_dash.dash_appstring
viz_app.index_string = base_dash.dash_appstring
model_app.index_string = base_dash.dash_appstring


application = DispatcherMiddleware(flask_app, {
    "/data": data_app.server,
    "/viz": viz_app.server,
    "/modeling": model_app.server
})
