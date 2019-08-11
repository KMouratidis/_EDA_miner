import os
import re

text = []

handler = text.append

handler("""
import dash
import dash_core_components as dcc
import dash_html_components as html

layouts = {}

""")

total_funcs_classes = 0
documented_funcs_classes = 0


def cleaning1(x):
    return x.replace("subclass",
                     "TEMPTEMP").replace("class ", "").replace(
        "TEMPTEMP", "subclass").replace("def ", "").strip()


for folder, folders, files in os.walk(os.path.dirname(os.path.dirname(__file__))):

    for file in files:

        # Ignore some files and folders. Some (e.g. reportapp) are only
        # in the private version (aka untested / underdeveloped / paused),
        # some are sensitive files (user database, environment variables),
        # some are temporary files, caches, etc. Ignore the flask app
        # because the views don't really need documentation
        if any(x in file for x in ["reportapp", "printable_layout",
                                   "users.db", "coverage", "cache",
                                   "base_dash.py", "temp_", "flask_app",
                                   "config", ".env"]):
            continue

        if any(x in folder for x in ["templates", "docs"]):
            continue

        if not file.endswith(".py"):
            continue

        if not folder.endswith("/"):
            folder = folder + "/"

        with open(folder + file) as f:
            rd = f.readlines()

        doc = False
        add_to_next = False
        prev_line = ""

        handler(f"""

layouts["{folder}{file[:-3]}"] = html.Div([""")

        for i, line in enumerate(rd):
            # If func/class and not private
            if ("def " in line or "class " in line) and not (
                    line.strip().startswith("def _") or line.strip().startswith(
                    "class _") or line.strip().startswith("#")) and not doc:
                total_funcs_classes += 1

            if '"""' in line:
                doc = not doc

                if i >= 1 and doc:
                    # function name

                    correct_line = i - 1
                    if "def " not in rd[correct_line] and "class " not in rd[
                        correct_line]:
                        while not ("def " in rd[correct_line] or "class " in rd[correct_line]):
                            correct_line -= 1
                    documented_funcs_classes += 1

                    if correct_line < i - 1:
                        line = " ".join(rd[j].strip() for j in range(correct_line, i))



                    handler(f'html.Br(), html.H3("""{cleaning1(rd[correct_line])} """, style={{"backgroundColor": "#AAA", "display": "inline"}}), ')
                    handler("html.Div([")

                    continue
                elif i >= 1 and not doc:
                    # handler(line)
                    handler(
                        """], style={"marginLeft": "20px", "backgroundColor": "#CCE"}),\n""")
                    pass

                    continue

                elif i == 0 and doc:
                    handler(f'html.H2("""{file}"""), ')
                    handler("html.Br(), html.Div([")


            elif doc:

                if not len(line):
                    continue

                if line.strip().endswith("\\"):
                    add_to_next = True
                    prev_line = prev_line + line.strip()[:-1]
                    continue

                elif add_to_next:
                    line = prev_line + line

                if line.strip().endswith(":") or line.strip().endswith("!"):
                    line = f'html.H3("""{line.strip()}"""), '

                elif line.strip().startswith("-"):
                    line = f'html.Li("""{line.strip()[1:]}"""), '

                elif not line.strip().startswith("<"):
                    line = f'html.P("""{line.strip()}"""), '

                handler("\t" + line.strip())

                if not line.strip().endswith("\\"):
                    prev_line = ""
                    add_to_next = False

        handler("])\n")

with open(os.path.abspath(os.path.dirname(__file__))
          + "/all_layouts.py", "w") as f:
    f.write("\n".join(text))
