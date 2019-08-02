from werkzeug.wsgi import DispatcherMiddleware

# from app import app as dash_server
from flask_app import flask_app

from data_server import app as data_app
from viz_server import app as viz_app
from model_server import app as model_app

from utils import r


application = DispatcherMiddleware(flask_app, {
    "/data": data_app.server,
    "/viz": viz_app.server,
    "/modeling": model_app.server
})
