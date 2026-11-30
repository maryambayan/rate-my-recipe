"""
Charts of the results.
"""

import matplotlib.pyplot as plt


def bar_chart(labels, heights, title, xlabel="", ylabel=""):
    """
    A simple bar chart.

    Parameters
    ----------
    labels : list or pandas.Index
        One label per bar.
    heights : list or pandas.Series
        One height per bar.
    title : str
        Title of the chart.
    xlabel, ylabel : str
        Names of the two axes.

    Returns
    -------
    matplotlib.figure.Figure
        The chart.
    """
    fig, ax = plt.subplots()
    bars = ax.bar(labels, heights)
    ax.bar_label(bars)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    ax.set_title(title)
    return fig
