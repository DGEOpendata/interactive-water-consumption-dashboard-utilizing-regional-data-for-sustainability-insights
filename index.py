python
import pandas as pd
import plotly.express as px
from dash import Dash, dcc, html, Input, Output

# Load the dataset
data_file = "water_consumption_data.csv"
data = pd.read_csv(data_file)

# Initialize Dash app
app = Dash(__name__)

# Layout of the dashboard
app.layout = html.Div([
    html.H1("Water Consumption Dashboard", style={"textAlign": "center"}),
    
    html.Div([
        html.Label("Select Region:"),
        dcc.Dropdown(
            id="region-dropdown",
            options=[{"label": region, "value": region} for region in data['Region'].unique()],
            value=data['Region'].unique()[0]
        )
    ], style={"width": "48%", "display": "inline-block"}),

    html.Div([
        html.Label("Select Year:"),
        dcc.Dropdown(
            id="year-dropdown",
            options=[{"label": year, "value": year} for year in data['Year'].unique()],
            value=data['Year'].unique()[0]
        )
    ], style={"width": "48%", "display": "inline-block"}),

    dcc.Graph(id="water-consumption-graph")
])

# Callback to update graph
@app.callback(
    Output("water-consumption-graph", "figure"),
    [Input("region-dropdown", "value"),
     Input("year-dropdown", "value")]
)
def update_graph(selected_region, selected_year):
    filtered_data = data[(data['Region'] == selected_region) & (data['Year'] == selected_year)]

    fig = px.bar(filtered_data, x="Month", y="Water Consumption (Million Cubic Meters)",
                 title=f"Water Consumption in {selected_region} for {selected_year}",
                 labels={"Water Consumption (Million Cubic Meters)": "Water Consumption (MCM)"})
    return fig

# Run the app
if __name__ == "__main__":
    app.run_server(debug=True)
