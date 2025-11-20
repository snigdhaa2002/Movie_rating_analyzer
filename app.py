from services.loader import load_movies
from services.analyzer import (
    get_total_movies,
    average_rating,
    top_n_movies,
    average_rating_by_genre,
)
from services.reporter import print_report

def main():
    movies = load_movies("data/movies.csv")
    total = get_total_movies(movies)
    avg = average_rating(movies)
    top3 = top_n_movies(movies, n=3)
    avg_by_genre = average_rating_by_genre(movies)

    print_report(total, avg, top3, avg_by_genre)

if __name__ == "__main__":
    main()
