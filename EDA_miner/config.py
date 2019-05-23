################## Private start ##################
import configparser
from sqlalchemy import create_engine
import os

config = configparser.ConfigParser()
config.read(os.path.abspath(os.path.join(os.path.dirname(__file__),
                                         'config.txt')))

engine = create_engine(config.get('database', 'con'))
################## Private end ##################
