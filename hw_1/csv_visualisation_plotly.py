# With help of AI Claude Sonnet 4
# Create data visualisation from csv file
# Use plotly library

import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots

CSV_PATH = "datasets/example_dataset.csv"

# Load the dataset
ds = pd.read_csv(CSV_PATH)
# ds.rename(columns={lambda x: x.strip()}, inplace=True)

# Convert time column to datetime
ds['time'] = pd.to_datetime(ds['time'])

# Create subplots with multiple charts
fig = make_subplots(
    rows=2, cols=2,
    subplot_titles=('Temperature Over Time', 'Humidity vs Temperature',
                   'Weather Parameters', 'Category Distribution'),
    specs=[[{'secondary_y': True}, {'type': 'scatter'}],
           [{'secondary_y': True}, {'type': 'pie'}]]
)

# 1. Time series plot for temperature and pressure
fig.add_trace(
    go.Scatter(x=ds['time'], y=ds['temperature'],
               name='Temperature (°C)', line=dict(color='red')),
    row=1, col=1
)
fig.add_trace(
    go.Scatter(x=ds['time'], y=ds['pressure'],
               name='Pressure (hPa)', line=dict(color='blue'), yaxis='y2'),
    row=1, col=1, secondary_y=True
)

# 2. Scatter plot: Humidity vs Temperature colored by category
colors = {'A': 'blue', 'B': 'green', 'C': 'red'}
for category in ds['category'].unique():
    data = ds[ds['category'] == category]
    fig.add_trace(
        go.Scatter(x=data['temperature'], y=data['humidity'],
                   mode='markers', name=f'Category {category}',
                   marker=dict(color=colors[category], size=8)),
        row=1, col=2
    )

# 3. Multiple parameters over time
fig.add_trace(
    go.Scatter(x=ds['time'], y=ds['humidity'],
               name='Humidity (%)', line=dict(color='green')),
    row=2, col=1
)
fig.add_trace(
    go.Scatter(x=ds['time'], y=ds['wind_speed'],
               name='Wind Speed (m/s)', line=dict(color='orange'), yaxis='y4'),
    row=2, col=1, secondary_y=True
)

# 4. Pie chart for category distribution
category_counts = ds['category'].value_counts()
fig.add_trace(
    go.Pie(labels=category_counts.index, values=category_counts.values,
           name="Categories"),
    row=2, col=2
)

# Update layout
fig.update_layout(
    height=800,
    title_text="Weather Data Analysis Dashboard",
    showlegend=True
)

# Update axes labels
fig.update_xaxes(title_text="Time", row=1, col=1)
fig.update_yaxes(title_text="Temperature (°C)", row=1, col=1)
fig.update_yaxes(title_text="Pressure (hPa)", row=1, col=1, secondary_y=True)

fig.update_xaxes(title_text="Temperature (°C)", row=1, col=2)
fig.update_yaxes(title_text="Humidity (%)", row=1, col=2)

fig.update_xaxes(title_text="Time", row=2, col=1)
fig.update_yaxes(title_text="Humidity (%)", row=2, col=1)
fig.update_yaxes(title_text="Wind Speed (m/s)", row=2, col=1, secondary_y=True)

# Show the plot
fig.show()
