def print_report(total, avg, top_movies, avg_by_genre):
    print("🎬 Movie Rating Report")
    print("Total Movies:", total)
    print("Average Rating:", round(avg, 2))

    print("\nTop Movies:")
    for i, m in enumerate(top_movies, 1):
        print(f"{i}. {m.title} ({m.genre}) — {m.rating}")

    print("\nAverage Rating by Genre:")
    for genre, rating in avg_by_genre.items():
        print(f"{genre}: {round(rating, 2)}")
