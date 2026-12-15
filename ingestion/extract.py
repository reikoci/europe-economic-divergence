import requests
import time
from ingestion.config import START_YEAR, END_YEAR
from ingestion.logger import get_logger

logger = get_logger(__name__)


def extract_data(country_code, indicator_code):
    """Fetch observations for one country-indicator pair from the World Bank API."""

    url = f"https://api.worldbank.org/v2/country/{country_code}/indicator/{indicator_code}"
    params = {
        "date": f"{START_YEAR}:{END_YEAR}",
        "format": "json",
        "per_page": 100
    }

    logger.info(f"Starting extraction for {country_code} - {indicator_code}")

    for attempt in range(3):
        try:
            response = requests.get(url, params=params, timeout=(10, 60))
            response.raise_for_status()
            data = response.json()

            if not isinstance(data, list) or len(data) < 2:
                logger.error(
                    f"Unexpected response format for {country_code} - {indicator_code}"
                )
                return None

            observations = data[1]

            if observations is None:
                logger.warning(
                    f"No observations returned for {country_code} - {indicator_code}"
                )
                return []

            logger.info(
                f"Successfully extracted {len(observations)} observations "
                f"for {country_code} - {indicator_code}"
            )
            return observations

        except requests.exceptions.JSONDecodeError as e:
            logger.error(
                f"Invalid JSON for {country_code} - {indicator_code}: {e}"
            )
            return None

        except requests.exceptions.RequestException as e:
            logger.warning(
                f"Attempt {attempt + 1}/3 failed for "
                f"{country_code} - {indicator_code}: {e}"
            )

            if e.response is None:
                logger.warning("No response received. Retrying...")
                if attempt < 2:
                    time.sleep(2 ** attempt)

            elif e.response.status_code == 429:
                retry_after = int(e.response.headers.get("Retry-After", 1))
                logger.warning(
                    f"Rate limited for {country_code} - {indicator_code}. "
                    f"Retrying after {retry_after} seconds."
                )
                if attempt < 2:
                    time.sleep(retry_after)

            elif 500 <= e.response.status_code < 600:
                logger.warning(
                    f"Server error {e.response.status_code}: {e.response.text}"
                )
                if attempt < 2:
                    time.sleep(2 ** attempt)

            elif 400 <= e.response.status_code < 500:
                logger.error(
                    f"Client error {e.response.status_code} for "
                    f"{country_code} - {indicator_code}: {e.response.text}"
                )
                return None

            else:
                logger.error(
                    f"Unexpected request error for "
                    f"{country_code} - {indicator_code}: {e}"
                )
                break

    logger.error(
        f"Extraction failed after 3 attempts for "
        f"{country_code} - {indicator_code}"
    )
    return None

    
# def extract_all_data():
#     """Extract and report data for every configured country-indicator combination."""
#     for country in COUNTRIES:
#         for indicator in INDICATORS.keys():
#             observations = extract_data(country, indicator)
#             if observations is not None:
#                 logger.info(f"Extracted {len(observations)} observations for {country} - {indicator}")
#             else:
#                 logger.error(f"Failed to extract data for {country} - {indicator}")

# if __name__ == "__main__":
#     extract_all_data()