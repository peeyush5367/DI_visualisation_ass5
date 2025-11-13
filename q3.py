import pandas as pd
import plotly.express as px
df = pd.read_csv("ASSIGNMENT 5/filestructure.csv")
fig = px.treemap(df,
path=['Folder', 'SubFolder', 'File'],
values='Size',
color='SubFolder',
title="File System TreeMap")
fig.show()