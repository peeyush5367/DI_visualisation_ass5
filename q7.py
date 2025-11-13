import pandas as pd
import networkx as nx
import plotly.graph_objects as go
df = pd.read_csv("ASSIGNMENT 5/email_network.csv")
G = nx.from_pandas_edgelist(df, 'Sender', 'Receiver')
deg = dict(G.degree())
centrality = nx.degree_centrality(G)

print("Degree Distribution:", deg)
print("Centrality:", centrality)