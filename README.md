# Rate My Recipe

A ranking of Food.com recipes by how much users like them, taking into account that recipes have very different numbers of reviews.

## Data

The data is the [Food.com Recipes and Interactions](https://www.kaggle.com/datasets/shuyangli94/food-com-recipes-and-user-interactions) dataset from Kaggle. Download `RAW_recipes.csv` and `RAW_interactions.csv` and put them in `data/raw/`. The files are too large for Git, so they are not in this repository.

## Libraries

| Library | Used for |
|---------|----------|
| `pandas` | loading, grouping and merging the data |
| `numpy` | the Wilson score |
| `matplotlib` | the bar charts |
| `ipykernel` | running the notebook |

Exact versions are listed in [`requirements.txt`](requirements.txt).

## Setup

You need Python 3.12 or newer. On a Mac, the command may be `python3` instead of `python`.

```bash
git clone https://github.com/maryambayan/rate-my-recipe.git
cd rate-my-recipe
python -m venv .venv
source .venv/bin/activate        # on Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Run

Open `notebooks/rate_my_recipe.ipynb`, choose the `.venv` kernel, and run all cells.

## Project structure

```
rate-my-recipe/
├── data/raw/                 # the two CSV files (not in Git)
├── notebooks/
│   └── rate_my_recipe.ipynb  # the analysis, step by step
├── rate_my_recipe/
│   ├── __init__.py
│   ├── data.py               # load the CSV files
│   ├── analysis.py           # computations on the reviews and the recipes
│   ├── ranking.py            # the scores and the top recipes
│   └── plots.py              # charts of the results
├── .gitignore
├── requirements.txt
└── README.md
```

## Choices

- Reviews with 0 stars are removed, because 0 seems to mean that no rating was given.
- For good minus bad and the Wilson score, 4 and 5 stars are good, 1 and 2 are bad, and 3 is left out.
- The final ranking uses the Bayesian average with C = 10 pretend reviews at the site average.
- For the cooking-time comparison, only recipes between 1 minute and 24 hours and with at least C reviews are kept.

## Sources

- Evan Miller, [How Not To Sort By Average Rating](https://www.evanmiller.org/how-not-to-sort-by-average-rating.html), for the Wilson score.
- Wikipedia, [Bayes estimator](https://en.wikipedia.org/wiki/Bayes_estimator), for the formula IMDb has used for its Top 250 list.
