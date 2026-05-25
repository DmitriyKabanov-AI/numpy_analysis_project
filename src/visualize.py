import plotly.graph_objects as go
import numpy as np

def plot_histogram(data, title="Histogram", bins=30, save_path=None):
    fig = go.Figure(data=[go.Histogram(x=data, nbinsx=bins)])
    fig.update_layout(
        title=title,
        xaxis_title='Value',
        yaxis_title='Frequency',
        bargap=0.1
    )
    if save_path:
        fig.write_html(save_path)
    else:
        fig.show()

def plot_random_walks(walks, title="Random Walks", save_path=None, max_lines=10):
    fig = go.Figure()
    n_walks = min(walks.shape[0], max_lines)
    for i in range(n_walks):
        fig.add_trace(go.Scatter(y=walks[i], mode='lines', name=f'Walk {i+1}', opacity=0.7))
    fig.update_layout(title=title, xaxis_title='Step', yaxis_title='Position')
    if save_path:
        fig.write_html(save_path)
    else:
        fig.show()

def plot_correlation_matrix(corr_matrix, save_path=None):
    fig = go.Figure(data=go.Heatmap(
        z=corr_matrix,
        text=np.round(corr_matrix, 2),
        texttemplate='%{text}',
        colorscale='RdBu',
        zmin=-1, zmax=1
    ))
    fig.update_layout(
        title='Correlation Matrix',
        xaxis_title='Feature',
        yaxis_title='Feature',
        width=600, height=500
    )
    if save_path:
        fig.write_html(save_path)
    else:
        fig.show()

def plot_singular_values(singular_vals, save_path=None):
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=np.arange(1, len(singular_vals)+1),
        y=singular_vals,
        mode='lines+markers',
        name='Singular values'
    ))
    fig.update_layout(
        title='Singular Values',
        xaxis_title='Index',
        yaxis_title='Singular value'
    )
    if save_path:
        fig.write_html(save_path)
    else:
        fig.show()