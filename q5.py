import pandas as pd
import plotly.express as px
df = pd.read_csv("ASSIGNMENT 5/tech_usage.csv")

fig = px.line(df, x="Year", y="Usage_Hours", color="Application",
title="Trends in Technology Usage Over Years",
markers=True)
fig.add_annotation(text="Rise of online apps post-2020",
x=2020, y=20, showarrow=True, arrowhead=2)
fig.show()