import plotly.express as px

# Sample data
data = {
    "Day": ["Mon", "Tue", "Wed", "Thu", "Fri"],
    "Sales": [120, 150, 110, 180, 210]
}

# Create and display the chart
fig = px.bar(data, x="Day", y="Sales", title="Weekly Sales")
fig.show()

