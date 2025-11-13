import streamlit as st
import pandas as pd
import plotly.express as px

# Load dataset
df = pd.read_csv("ASSIGNMENT 5/learning_progress.csv")

# Dashboard title
st.title("Online Learning Analytics Dashboard")

# Bar chart — Course Completion Rate
fig1 = px.bar(
    df,
    x="Student",
    y="Completion_%",
    color="Course",
    title="Course Completion Rate"
)
st.plotly_chart(fig1)

# Scatter plot — Average Marks vs Completion
fig2 = px.scatter(
    df,
    x="Course",
    y="Average_Marks",
    size="Completion_%",
    title="Average Marks vs Completion"
)
st.plotly_chart(fig2)
