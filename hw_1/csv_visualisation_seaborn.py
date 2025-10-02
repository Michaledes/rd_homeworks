# With help of AI Claude Sonnet 4
# Create data visualisation from csv file
# Use seaborn library

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Set seaborn style
sns.set_style("whitegrid")
sns.set_palette("husl")

CSV_PATH = "datasets/example_dataset.csv"

# Load the dataset
ds = pd.read_csv(CSV_PATH)
# ds.rename(columns={lambda x: x.strip()}, inplace=True)

# Convert time column to datetime
ds['time'] = pd.to_datetime(ds['time'])

# Extract hour for better time-based analysis
ds['hour'] = ds['time'].dt.hour

# Create a figure with multiple subplots
fig, axes = plt.subplots(2, 3, figsize=(18, 12))
fig.suptitle('Weather Data Analysis with Seaborn', fontsize=16, fontweight='bold')

# 1. Line plot: Temperature over time
sns.lineplot(data=ds, x='hour', y='temperature', ax=axes[0, 0], marker='o', linewidth=2)
axes[0, 0].set_title('Temperature Throughout the Day')
axes[0, 0].set_xlabel('Hour of Day')
axes[0, 0].set_ylabel('Temperature (°C)')

# 2. Scatter plot: Humidity vs Temperature with category coloring
sns.scatterplot(data=ds, x='temperature', y='humidity', hue='category',
                size='wind_speed', sizes=(50, 200), ax=axes[0, 1], alpha=0.8)
axes[0, 1].set_title('Humidity vs Temperature by Category')
axes[0, 1].set_xlabel('Temperature (°C)')
axes[0, 1].set_ylabel('Humidity (%)')

# 3. Box plot: Temperature distribution by category
sns.boxplot(data=ds, x='category', y='temperature', ax=axes[0, 2])
axes[0, 2].set_title('Temperature Distribution by Category')
axes[0, 2].set_xlabel('Category')
axes[0, 2].set_ylabel('Temperature (°C)')

# 4. Violin plot: Wind speed distribution by category
sns.violinplot(data=ds, x='category', y='wind_speed', ax=axes[1, 0])
axes[1, 0].set_title('Wind Speed Distribution by Category')
axes[1, 0].set_xlabel('Category')
axes[1, 0].set_ylabel('Wind Speed (m/s)')

# 5. Heatmap: Correlation matrix
# Select only numeric columns for correlation
numeric_cols = ['temperature', 'humidity', 'pressure', 'wind_speed', 'hour']
correlation_matrix = ds[numeric_cols].corr()
sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', center=0,
            square=True, ax=axes[1, 1])
axes[1, 1].set_title('Correlation Matrix')

# 6. Regression plot: Temperature vs Pressure
sns.regplot(data=ds, x='temperature', y='pressure', ax=axes[1, 2],
            scatter_kws={'alpha': 0.6}, line_kws={'color': 'red'})
axes[1, 2].set_title('Temperature vs Pressure (with trend)')
axes[1, 2].set_xlabel('Temperature (°C)')
axes[1, 2].set_ylabel('Pressure (hPa)')

# Adjust layout
plt.tight_layout()
plt.show()
