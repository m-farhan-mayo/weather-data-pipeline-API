import requests
import time

API_KEY = 'WEATHER API KEY '
BASE_URL = "http://api.weatherstack.com/current?access_key={key}&query={city}"

def fetch_data(city: str):
    """Fetch weather data for a given city from the Weatherstack API."""
    try:
        # Construct API URL dynamically
        complete_url = BASE_URL.format(key=API_KEY, city=city)
        print(f"🌦 Fetching weather data for {city}...")

        response = requests.get(complete_url)
        response.raise_for_status()  # Raises HTTPError for 4xx/5xx

        data = response.json()

        # Handle API-side errors (e.g., invalid key, rate limit)
        if 'error' in data:
            error_info = data['error'].get('info', 'Unknown API error')
            print(f"❌ Weatherstack API Error for {city}: {error_info}")

            # Handle rate limiting gracefully
            if 'limit' in error_info.lower() or 'too many requests' in error_info.lower():
                print("⏳ Rate limit hit — waiting 10 seconds before retry...")
                time.sleep(10)
                return fetch_data(city)  # retry once

            return None

        print(f"✅ Successfully fetched weather data for {city}")
        return data

    except requests.exceptions.HTTPError as e:
        print(f"⚠️ HTTP Error for {city}: {e}")
        return None
    except requests.exceptions.RequestException as e:
        print(f"⚠️ Network Error fetching data for {city}: {e}")
        return None
    except Exception as e:
        print(f"🚨 Unexpected error for {city}: {e}")
        return None
