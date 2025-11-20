def get_total_movies(movies):
    return len(movies)

def average_rating(movies):
    ratings = [m.rating for m in movies]
    return sum(ratings) / len(ratings)

def top_n_movies(movies, n=3):
    return sorted(movies, key=lambda m: m.rating, reverse=True)[:n]

def average_rating_by_genre(movies):
    genre_dict = {}
    for m in movies:
        genre_dict.setdefault(m.genre, []).append(m.rating)
    
    return {g: sum(r)/len(r) for g, r in genre_dict.items()}
