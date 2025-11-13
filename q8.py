import pandas as pd
import plotly.express as px
df = pd.read_csv("ASSIGNMENT 5/taxonomy.csv")
fig = px.sunburst(df,
path=['Domain', 'Category', 'Topic', 'Subtopic'],
title="Knowledge Hierarchy - Computer Science")
fig.show()