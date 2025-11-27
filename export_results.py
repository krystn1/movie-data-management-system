import pandas as pd
from mongo_connect import connect_mongo


def export_partial_data():
    collection = connect_mongo()
    try:
        # Fetch only specific fields
        cursor = collection.find({}, {"id": 1, "title": 1, "year": 1, "rating": 1, "director": 1})

        # Convert the cursor (MongoDB data) into a list
        data = list(cursor)

        # Create a pandas DataFrame from the list
        df = pd.DataFrame(data)

        # Export the DataFrame to a CSV file
        df.to_csv("partial_data.csv", index=False)
        print("Exported selected fields to partial_data.csv successfully!")

    except Exception as e:
        print("Error exporting data:", e)


if __name__ == "__main__":
    export_partial_data()