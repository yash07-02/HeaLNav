"""Seed sample pollution data into MongoDB."""
from pymongo import MongoClient
from pymongo.errors import ServerSelectionTimeoutError

SAMPLE_DATA = [
    {
        "location": {"type": "Point", "coordinates": [77.2090, 28.6139]},
        "aqi": 152,
        "pm25": 95,
        "pm10": 180,
        "no2": 65,
        "o3": 48,
        "so2": 25,
    },
    {
        "location": {"type": "Point", "coordinates": [77.1984, 28.5892]},
        "aqi": 98,
        "pm25": 52,
        "pm10": 95,
        "no2": 38,
        "o3": 62,
        "so2": 15,
    },
    {
        "location": {"type": "Point", "coordinates": [77.3210, 28.7041]},
        "aqi": 175,
        "pm25": 112,
        "pm10": 210,
        "no2": 78,
        "o3": 35,
        "so2": 30,
    },
    {
        "location": {"type": "Point", "coordinates": [77.0690, 28.4089]},
        "aqi": 65,
        "pm25": 35,
        "pm10": 60,
        "no2": 25,
        "o3": 75,
        "so2": 8,
    },
    {
        "location": {"type": "Point", "coordinates": [77.2833, 28.5355]},
        "aqi": 128,
        "pm25": 78,
        "pm10": 155,
        "no2": 55,
        "o3": 52,
        "so2": 20,
    },
]

MONGO_URI = "mongodb://localhost:27017/pollution_map"


def main():
    try:
        client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=5000)
        client.admin.command('ping')
    except ServerSelectionTimeoutError as exc:
        print(f"ERROR: Cannot connect to MongoDB at {MONGO_URI}: {exc}")
        return

    db = client.get_database()
    db.pollution_data.create_index([("location", "2dsphere")])
    db.pollution_data.create_index([("timestamp", 1)])

    inserted = db.pollution_data.insert_many(SAMPLE_DATA)
    print(f"Inserted {len(inserted.inserted_ids)} sample pollution records.")
    print("Indexes ensured: location 2dsphere, timestamp")

    sample_count = db.pollution_data.count_documents({})
    print(f"Total pollution_data documents: {sample_count}")

    client.close()


if __name__ == '__main__':
    main()
