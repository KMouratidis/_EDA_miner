# This used to be a hidden file with configurations that were bassed to the environment.
# That cause problems with sh/bash in Docker. Fuck that. No reason it can't be in Python.
# Or at least that is part of the idea. For tools like TravisCI we still need to get these
# from the environment, but at least now there is a backup way. Define these as a dict 
# and use either this dict's or os.environ's get method.

import os

top_level_dir = os.path.abspath(os.curdir)

var_configs = dict(
    MAIL_USERNAME = "k.mouratidis@hotmail.com",
    MAIL_PASSWORD = "************",
    DATABASE_URI = f"sqlite:///{top_level_dir}/users.db",

    # Mode can be PROD, DEBUG, DEV, TEST. Only DEBUG is handled now.
    MODE = "DEBUG",

    GOOGLE_CLIENT_ID = "************",
    GOOGLE_PROJECT_ID = "************",
    GOOGLE_AUTH_URI = "https://accounts.google.com/o/oauth2/auth",
    GOOGLE_TOKEN_URI = "https://oauth2.googleapis.com/token",
    GOOGLE_AUTH_PROVIDER = "https://www.googleapis.com/oauth2/v1/certs",
    GOOGLE_CLIENT_SECRET = "************",
)
