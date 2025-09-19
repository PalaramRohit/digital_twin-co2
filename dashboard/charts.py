import plotly.express as px

def plot_co2_heatmap(data):
    fig = px.bar(data, x='Zone', y='CO₂ (ppm)', color='Zone')
    return fig
