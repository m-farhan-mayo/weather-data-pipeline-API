import psycopg2
from psycopg2 import sql 

# --- 1. Connection Function ---
def connect_to_db():
    conn = None # Initialize conn outside try block
    try:
        conn = psycopg2.connect(
            host="db",
            port="5432",
            database="db",
            user="farhan",
            password="farhan"
        )
        print("Successfully connected to the PostgreSQL database.")
        return conn 
    except psycopg2.OperationalError as e:
        # Check if the error is due to connection refusal
        if "Connection refused" in str(e):
             print("\n🚨 CONNECTION REFUSED ERROR 🚨")
             print("Please ensure your Docker container is running (docker-compose up -d) and the user/password are correct.")
        else:
             print(f"Operational Error: {e}")
        return None

# --- 2. Table Creation Function ---
def create_table(conn):
    if conn is None:
        print("Cannot create table: Database connection failed.")
        return

    try:
        with conn.cursor() as cursor:
            # FIX 1: Split CREATE SCHEMA and CREATE TABLE into separate commands (or use ;)
            # FIX 2: Corrected schema to 'weather_data' to match existing references
            
            # 1. Create the Schema
            cursor.execute("CREATE SCHEMA IF NOT EXISTS dev;")
            
            # 2. Create the Table within the schema
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS dev.raw_weather_data (
                    id SERIAL PRIMARY KEY,
                    city text,
                    temperature FLOAT,
                    wind_descriptions TEXT,
                    wind_speed FLOAT,
                    time TIMESTAMP,
                    inserted_at TIMESTAMP DEFAULT NOW(),
                    utc_offset TEXT
                );
            """)
        
        conn.commit()
        print("Table 'dev.raw_weather_data' created or already exists.")
        
    except psycopg2.Error as e:
        print(f"Error creating table: {e}")
        conn.rollback()
        
    # Note: Using 'with conn.cursor() as cursor:' automatically handles cursor.close()
