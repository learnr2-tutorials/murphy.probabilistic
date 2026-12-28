# Makes inst/tutorials/recommender-systems/data/ratings.csv: a simulated ratings
# matrix, low rank plus noise, with most entries missing.
# Usage: python make_recommender_data.py <out.csv>
import sys
import numpy as np
import pandas as pd

rng = np.random.default_rng(2022)
n_users, n_movies = 500, 150
genres = np.array(["action", "comedy", "drama", "documentary"])
centers = np.array([[0.0, -1.0], [-1.0, 0.0], [1.0, 0.0], [0.0, 1.0]])
movie_genre = rng.integers(0, 4, n_movies)
V = centers[movie_genre] + rng.normal(0, 0.3, (n_movies, 2))   # movie factors
U = rng.normal(0, 0.8, (n_users, 2))                            # user factors
b = rng.normal(0, 0.4, n_users)                                 # user baselines
c = rng.normal(0, 0.4, n_movies)                                # movie baselines
# Popularity: a few movies are rated by many users, most by few.
popularity = 1 / (np.arange(n_movies) + 1) ** 1.2
popularity = popularity[rng.permutation(n_movies)]
popularity /= popularity.sum()
n_rated = np.minimum(5 + rng.geometric(1 / 15, n_users), n_movies)
rows = []
for u in range(n_users):
    for i in rng.choice(n_movies, n_rated[u], replace=False, p=popularity):
        y = 3.5 + b[u] + c[i] + U[u] @ V[i] + rng.normal(0, 0.7)
        rows.append((u, i, int(np.clip(np.rint(y), 1, 5))))
ratings = pd.DataFrame(rows, columns=["user", "movie", "rating"])
ratings["genre"] = genres[movie_genre[ratings["movie"]]]
ratings["set"] = np.where(rng.random(len(ratings)) < 0.2, "test", "train")
ratings = ratings.sort_values(["user", "movie"]).reset_index(drop=True)
ratings.to_csv(sys.argv[1], index=False)
print(ratings.shape)
