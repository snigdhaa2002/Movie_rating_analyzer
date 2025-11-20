class Movie:
    def __init__(self, movie_id, title, genre, rating, year=None):
        self.id = movie_id
        self.title = title
        self.genre = genre
        self.rating = float(rating)
        self.year = year
