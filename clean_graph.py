# Code to import the graph and only extract the nodes and links

import json

SLUG = "Delhi-India-Dhaka"

# Load the graph
with open(f'graph-{SLUG}.json', 'r') as f:
    graph = json.load(f)

# Extract the nodes and links
nodes = graph['nodes']
links = graph['links']

# Combine the 