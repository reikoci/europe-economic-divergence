import requests
import time
from ingestion.config import COUNTRIES, INDICATORS, START_YEAR, END_YEAR

def extract_data(country_code, indicator_code):
    """Fetch observations for one country-indicator pair from the World Bank API."""

    # Restrict the request to the configured year range and return JSON.
    url = f"https://api.worldbank.org/v2/country/{country_code}/indicator/{indicator_code}"
    params = {
        "date": f"{START_YEAR}:{END_YEAR}",
        "format": "json",
        "per_page": 100
    }

    # Retry transient HTTP and connection failures with exponential backoff.
    for attempt in range(3):
        try:
            response = requests.get(url, params=params, timeout=(10, 60))
            response.raise_for_status()
            data = response.json()

            # The World Bank response contains metadata first and observations second.
            if not isinstance(data, list) or len(data) < 2:
                print(f"Unexpected response format for {country_code} - {indicator_code}")
                return None

            return data[1] if data[1] is not None else []

        except requests.exceptions.RequestException as e:
            print(f"Attempt {attempt + 1}/3 failed: {e}")

            if attempt < 2:
                time.sleep(2 ** attempt)

        except ValueError as e:
            print(f"Invalid JSON for {country_code} - {indicator_code}: {e}")
            return None

    return None
    
def extract_all_data():
    """Extract and report data for every configured country-indicator combination."""
    for country in COUNTRIES:
        for indicator in INDICATORS.keys():
            observations = extract_data(country, indicator)
            if observations is not None:
                print(f"Extracted {len(observations)} observations for {country} - {indicator}")
            else:
                print(f"Failed to extract data for {country} - {indicator}")

if __name__ == "__main__":
    extract_all_data()