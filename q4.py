from dash import Dash, dcc, html, Input, Output
import plotly.express as px
import pandas as pd

# Load dataset
df = pd.read_csv("ASSIGNMENT 5/business_sales.csv")

# Initialize app
app = Dash(__name__)

# Layout
app.layout = html.Div([
    html.H1("Business Insights Dashboard"),
    
    # Dropdown for region selection
    dcc.Dropdown(
        options=[{'label': r, 'value': r} for r in df['Region'].unique()],
        id='region',
        value=df['Region'].unique()[0],  # set first region as default
        clearable=False
    ),

    # Graph
    dcc.Graph(id='sales_chart')
])

# Callback to update chart
@app.callback(
    Output('sales_chart', 'figure'),
    Input('region', 'value')
)
def update_chart(region):
    filtered = df[df['Region'] == region]
    fig = px.bar(
        filtered,
        x='Month',
        y='Sales',
        color='Region',
        title=f"Monthly Sales in {region}"
    )
    return fig

# Run server
if __name__ == "__main__":
    app.run_server(debug=True)
