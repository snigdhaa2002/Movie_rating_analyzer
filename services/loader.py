import csv
from models.movie import Movie

def load_movies(path):
    movies = []
    with open(path, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            movies.append(
                Movie(
                    row["id"],
                    row["title"],
                    row["genre"],
                    row["rating"],
                    row["year"]
                )
            )
    return movies
