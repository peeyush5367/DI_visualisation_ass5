import pandas as pd
import plotly.express as px

# Load dataset
df = pd.read_csv("ASSIGNMENT 5/project_dataset.csv")

# Bar chart - Users
fig1 = px.bar(df, x="Application", y="Users", title="User Distribution by Application")
fig1.show()

# Line chart - Revenue growth
fig2 = px.line(df, x="Application", y="Revenue", markers=True, title="Revenue by Application")
fig2.show()

# Pie chart - Revenue share
fig3 = px.pie(df, values="Revenue", names="Application", title="Revenue Contribution")
fig3.show()
