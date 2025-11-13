import pandas as pd
import plotly.express as px
# Load data
df = pd.read_csv("ASSIGNMENT 5/org_hierarchy.csv")
# Sunburst chart for hierarchy
fig = px.sunburst(df,
path=['Level1', 'Level2', 'Level3'],
title="Company Organizational Structure",
color='Level2')
fig.update_traces(textinfo='label+percent parent')
fig.show()