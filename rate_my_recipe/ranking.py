"""
Scores to rank the recipes, and the top recipes for a score.
"""

import numpy as np


def wilson_score(n_good, n_total, z=1.96):
    """
    Lowest value of the Wilson confidence range for the share of good reviews.

    Parameters
    ----------
    n_good : pandas.Series
        Number of good reviews of each recipe.
    n_total : pandas.Series
        Number of good and bad reviews of each recipe.
    z : float
        1.96 gives a 95% confidence range.

    Returns
    -------
    pandas.Series
        The score of each recipe, between 0 and 1 (NaN when n_total is 0).
    """
    # share of good reviews
    p = n_good / n_total
    # more reviews give a smaller uncertainty
    uncertainty = np.sqrt((p * (1 - p) + z**2 / (4 * n_total)) / n_total)
    return (p + z**2 / (2 * n_total) - z * uncertainty) / (1 + z**2 / n_total)


def bayesian_avg(n_reviews, avg_rating, site_avg, c):
    """
    Average rating with c pretend reviews at the site average.

    Parameters
    ----------
    n_reviews : int or pandas.Series
        Number of real reviews.
    avg_rating : float or pandas.Series
        Average of the real reviews.
    site_avg : float
        Average of all the reviews.
    c : int
        Number of pretend reviews.

    Returns
    -------
    float or pandas.Series
        The Bayesian average.
    """
    # all the stars, real and pretend, divided by the number of reviews
    return (n_reviews * avg_rating + c * site_avg) / (n_reviews + c)


def top_recipes(recipe_stats, column, n=10):
    """
    The n recipes with the highest value in a column.

    Recipes with the same value are sorted by name.

    Parameters
    ----------
    recipe_stats : pandas.DataFrame
        One row per recipe, with a name column.
    column : str
        The column to rank by.
    n : int
        How many recipes to keep.

    Returns
    -------
    pandas.DataFrame
        The top n recipes.
    """
    ranked = recipe_stats.sort_values([column, "name"], ascending=[False, True])
    return ranked.head(n)
