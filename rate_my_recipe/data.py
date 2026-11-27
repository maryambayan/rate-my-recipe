"""
Load the Food.com data from the CSV files.
"""

import os

import pandas as pd


def load_data(data_dir):
    """
    Load the recipes and the reviews.

    Parameters
    ----------
    data_dir : str
        Folder with RAW_recipes.csv and RAW_interactions.csv.

    Returns
    -------
    recipes : pandas.DataFrame
        One row per recipe.
    reviews : pandas.DataFrame
        One row per review.

    Raises
    ------
    FileNotFoundError
        If one of the two files is missing.
    """
    try:
        recipes = pd.read_csv(os.path.join(data_dir, "RAW_recipes.csv"))
        reviews = pd.read_csv(os.path.join(data_dir, "RAW_interactions.csv"))
    except FileNotFoundError:
        raise FileNotFoundError(
            "Data not found. Download the two CSV files from Kaggle into data/raw/."
        )
    return recipes, reviews
