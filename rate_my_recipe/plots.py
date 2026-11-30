"""
Charts of the results.
"""

import matplotlib.pyplot as plt

MAIN_COLOR = "#7A88C0"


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
    bars = ax.bar(labels, heights, color=MAIN_COLOR)
    ax.bar_label(bars)
    # the top and right lines of the frame carry no information
    ax.spines[["top", "right"]].set_visible(False)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    ax.set_title(title)
    return fig
