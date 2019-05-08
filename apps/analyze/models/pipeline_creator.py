"""
TBW...
"""

import networkx as nx
from sklearn.pipeline import Pipeline, FeatureUnion
from apps.analyze.models import pipeline_classes


def _traverse_graph(curr_node, G, mapper):
    parents = list(G.predecessors(curr_node))

    if len(parents) == 0:
        return mapper[curr_node]
    else:
        return Pipeline([
            ("union", FeatureUnion([
                (f"{name}", _traverse_graph(name, G, mapper))
                for name in parents
                if name in mapper
            ])),
            (curr_node, mapper[curr_node])
        ])


def create_pipelines(data, node_options):
    """
    This function takes the data from the cytoscape graph and the node
    options (dicts as in `Model_Builder.py`) and returns a list of
    sklearn pipelines along with their terminal nodes. This uses
    networkx for easier traversal.
    """

    G = nx.DiGraph()
    terminal_nodes = []

    edges = [elem for elem in data if "source" in elem["data"]]
    nodes = [elem for elem in data if "source" not in elem["data"]]

    mapper = {}
    for node in nodes:
        G.add_node(node["data"]["id"])
        # From each of these we will start a reverse search to construct the
        # pipeline. We check to see if the node is a model (in contrast to
        # transformers, input, etc)
        if node_options[node["data"]["node_type"]]["parent"] == "models":
            terminal_nodes.append(node["data"]["id"])

        node_info = node_options[node["data"]["node_type"]]
        mapper[node["data"]["id"]] = node_info["func"](**node["data"]["func_params"])

    for edge in edges:
        G.add_edge(edge["data"]["source"], edge["data"]["target"])

    pipelines = []
    for terminal_node in terminal_nodes:
        pipelines.append(_traverse_graph(terminal_node, G, mapper))

    return pipelines, terminal_nodes


def find_pipeline_input(GOAL):
    # The goal is the stopping criteria for the recursion
    # It should be a sklearn-like class
    def _find_pipeline_input(pipe):
        """Find the input node of the graph"""

        # TODO: This needs a better / cleaner implementation
        if isinstance(pipe, Pipeline):
            steps = [step[1] for step in pipe.steps]

        elif isinstance(pipe, FeatureUnion):
            steps = [transformer[1] for transformer in pipe.transformer_list]
        else:
            if isinstance(pipe, GOAL):
                return pipe

            steps = []

        for step in steps:
            ret = _find_pipeline_input(step)
            if isinstance(ret, GOAL):
                return ret

    return _find_pipeline_input
