import sys
import os
import warnings

sys.path.insert(0, os.path.abspath("../EDA_miner"))
warnings.filterwarnings("ignore")

from menus import button_toggle


def test_sidebar_hide():
    assert eval(button_toggle(5))["response"]["props"]["style"]["display"] == "none"

def test_sidebar_show():
    assert eval(button_toggle(4))["response"]["props"]["style"]["display"] == "block"