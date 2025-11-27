from movie_operations import (
    import_movies,
    add_movie,
    get_movie_by_title,
    update_movie_rating,
    delete_movie,
    year_with_most_movies,
    average_votes_per_year,
    movies_after_1999
)
from export_results import export_partial_data


def main():
    print("Starting Movie Data Management System...\n")

    # Import Data
    import_movies()

    # Perform CRUD Operations
    add_movie({
        "title": "New World",
        "year": 2022,
        "rating": "PG-13",
        "Director": "Ogbu Henry",
        "Votes": 5500
    })
    get_movie_by_title("New World")
    update_movie_rating("New World", "R")

    # Run Analytics
    movies_after_1999()
    year_with_most_movies()
    average_votes_per_year(2007)

    delete_movie("New World")

    # Export the data
    export_partial_data()

    print("\nAll tasks completed successfully!")


if __name__ == "__main__":
    main()