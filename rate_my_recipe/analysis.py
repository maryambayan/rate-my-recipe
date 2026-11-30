"""
Computations on the reviews and the recipes.
"""

import pandas as pd


def count_and_average(reviews):
    """
    Number of reviews and average rating of each recipe.

    Parameters
    ----------
    reviews : pandas.DataFrame
        One row per review, with recipe_id and rating columns.

    Returns
    -------
    pandas.DataFrame
        One row per recipe, with recipe_id, n_reviews and avg_rating.
    """
    recipe_stats = reviews.groupby("recipe_id").agg(
        n_reviews=("rating", "count"),
        avg_rating=("rating", "mean"),
    )
    # make recipe_id a column again, so other tables can be merged on it
    return recipe_stats.reset_index()


def add_column(recipe_stats, recipes, column):
    """
    Add one column of the recipes table to the recipe statistics.

    Parameters
    ----------
    recipe_stats : pandas.DataFrame
        One row per recipe, with a recipe_id column.
    recipes : pandas.DataFrame
        The recipes table, with an id column.
    column : str
        The column of the recipes table to add, e.g. "name".

    Returns
    -------
    pandas.DataFrame
        The recipe statistics with the new column.
    """
    # rename id so that both tables have a recipe_id column to merge on
    extra = recipes[["id", column]].rename(columns={"id": "recipe_id"})
    return recipe_stats.merge(extra, on="recipe_id", how="left", validate="one_to_one")


def perfect_share_by_reviews(recipe_stats):
    """
    Number of recipes and share with a perfect average for four review-count groups.

    Parameters
    ----------
    recipe_stats : pandas.DataFrame
        One row per recipe, with n_reviews and avg_rating columns.

    Returns
    -------
    pandas.DataFrame
        One row per review-count group, with n_recipes and perfect_share.
    """
    # work on a copy, so the table outside the function does not change
    recipe_stats = recipe_stats.copy()
    recipe_stats["review_group"] = pd.cut(
        recipe_stats["n_reviews"],
        bins=[0, 1, 10, 100, recipe_stats["n_reviews"].max()],  # upper edge included
        labels=["1", "2 to 10", "11 to 100", "More than 100"],
    )
    recipe_stats["perfect"] = recipe_stats["avg_rating"] == 5
    return recipe_stats.groupby("review_group").agg(
        n_recipes=("perfect", "count"),
        perfect_share=("perfect", "mean"),
    )


def add_good_bad(recipe_stats, reviews):
    """
    Add the number of good (4 and 5 stars) and bad (1 and 2 stars) reviews.

    Reviews with 3 stars are neither good nor bad.

    Parameters
    ----------
    recipe_stats : pandas.DataFrame
        One row per recipe, with a recipe_id column.
    reviews : pandas.DataFrame
        One row per review, with recipe_id and rating columns.

    Returns
    -------
    pandas.DataFrame
        The recipe statistics with n_good and n_bad columns.
    """
    # work on a copy, so the reviews table outside the function does not change
    reviews = reviews.copy()
    reviews["good"] = reviews["rating"] >= 4
    reviews["bad"] = reviews["rating"] <= 2
    good_bad = reviews.groupby("recipe_id").agg(
        n_good=("good", "sum"),
        n_bad=("bad", "sum"),
    )
    # make recipe_id a column again for the merge
    good_bad = good_bad.reset_index()
    return recipe_stats.merge(
        good_bad, on="recipe_id", how="left", validate="one_to_one"
    )


def score_by_time(timed_recipes):
    """
    Number of recipes and average Bayesian score for four cooking-time groups.

    Parameters
    ----------
    timed_recipes : pandas.DataFrame
        One row per recipe, with minutes (from 1 to 1440) and bayesian columns.

    Returns
    -------
    pandas.DataFrame
        One row per cooking-time group, with n_recipes and avg_score.
    """
    # work on a copy, so the table outside the function does not change
    timed_recipes = timed_recipes.copy()
    timed_recipes["time_group"] = pd.cut(
        timed_recipes["minutes"],
        bins=[0, 30, 60, 120, 24 * 60],  # each group includes its upper edge
        labels=["Up to 30 min", "30 to 60 min", "1 to 2 hours", "2 to 24 hours"],
    )
    return timed_recipes.groupby("time_group").agg(
        n_recipes=("bayesian", "count"),
        avg_score=("bayesian", "mean"),
    )
