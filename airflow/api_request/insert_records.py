from api_request.weather_api import  fetch_data
from api_request.db_utils import connect_to_db, create_table

def insert_data(conn, data):
    with conn.cursor() as cursor:
        weather = data.get('current', {})
        location = data.get('location', {})

        cursor.execute("""
            INSERT INTO dev.raw_weather_data (
                city, temperature, wind_descriptions, wind_speed, time, inserted_at, utc_offset
            ) VALUES (%s, %s, %s, %s, %s, NOW(), %s)
        """, (
            location.get('name'),
            weather.get('temperature'),
            weather.get('weather_descriptions', ['Unknown'])[0],
            weather.get('wind_speed'),
            location.get('localtime'),
            location.get('utc_offset')
        ))
    conn.commit()
    print("✅ Weather Data Inserted!")


def main():
    print("🚀 Starting Data Pipeline...")

    data = fetch_data('Lahore')       # 1. Fetch Data
    if data is None:
        print("❌ No Data Fetched — Pipeline Stopped.")
        return

    conn = connect_to_db()            # 2. Connect to DB
    if not conn:
        print("❌ Pipeline Stopped: No DB Connection")
        return

    create_table(conn)                # 3. Create Table
    insert_data(conn, data)           # 4. Insert Data

    conn.close()
    print("🔚 Pipeline Completed & DB Connection Closed")


if __name__ == "__main__":
    main()
