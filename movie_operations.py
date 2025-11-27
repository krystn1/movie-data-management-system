import json
from mongo_connect import connect_mongo

def import_movies():
    collection = connect_mongo()
    try:
        # Load the JSON file
        with open("movies.json", "r") as file:
            movies_data = json.load(file)

        # Insert into MongoDB
        result = collection.insert_many(movies_data)
        print(f"{len(result.inserted_ids)} movie records inserted successfully!")

    except Exception as e:
        print("Error importing movies:", e)

if __name__ == "__main__":
    import_movies()


# --- CREATE ---
def add_movie(movie):
    collection = connect_mongo()
    result = collection.insert_one(movie)
    print(f"Movie added with ID: {result.inserted_id}")

# --- READ ---
def get_movie_by_title(title):
    collection = connect_mongo()
    movie = collection.find_one({"title": title})
    if movie:
        print("Found Movie:", movie)
    else:
        print(f"No movie found with title '{title}'")

# --- UPDATE ---
def update_movie_rating(title, new_rating):
    collection = connect_mongo()
    result = collection.update_one({"title": title}, {"$set": {"rating": new_rating}})
    if result.modified_count > 0:
        print(f"Updated '{title}' rating to {new_rating}.")
    else:
        print(f"No movie found with title '{title}' to update.")

# --- DELETE ---
def delete_movie(title):
    collection = connect_mongo()
    result = collection.delete_one({"title": title})
    if result.deleted_count > 0:
        print(f"Deleted movie '{title}'.")
    else:
        print(f"No movie found with title '{title}' to delete.")


# Find the Year with Most Movies
def year_with_most_movies():
    collection = connect_mongo()
    pipeline = [
        {"$group": {"_id": "$year", "count": {"$sum": 1}}},
        {"$sort": {"count": -1}},
        {"$limit": 1}
    ]
    result = list(collection.aggregate(pipeline))
    print("Year with Most Movies:", result)


# Find Average Votes for Movies in a Given Year
def average_votes_per_year(year):
    collection = connect_mongo()
    pipeline = [
        {"$match": {"year": year}},
        {"$group": {"_id": "$year", "avg_votes": {"$avg": "$votes"}}}
    ]
    result = list(collection.aggregate(pipeline))
    avg = result[0]['avg_votes']
    print(f"Average Votes in {year}: {avg:.2f}")

# Count Movies Released After 1999
def movies_after_1999():
    collection = connect_mongo()
    count = collection.count_documents({"year": {"$gt": 1999}})
    print(f"Movies released after 1999: {count}")

if __name__ == "__main__":
    # year_with_most_movies()
    # average_votes_per_year(2007)
    # movies_after_1999()
    pass