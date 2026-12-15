import os
import dotenv
import psycopg
from ingestion.config import END_YEAR, START_YEAR
from ingestion.logger import get_logger

logger = get_logger(__name__)

dotenv.load_dotenv()

def get_postgres_connection():
    """Establish and return a connection to the PostgreSQL database."""

    # Retrieve database credentials from environment variables
    postgres_db = os.getenv("POSTGRES_DB")
    postgres_user = os.getenv("POSTGRES_USER")
    postgres_password = os.getenv("POSTGRES_PASSWORD")

    # Check that all required environment variables are available
    if not all([postgres_db, postgres_user, postgres_password]):
        logger.error("Missing PostgreSQL environment variables.")
        return None

    try:
        # Connect to the PostgreSQL database
        conn = psycopg.connect(
            host="127.0.0.1",
            dbname=postgres_db,
            user=postgres_user,
            password=postgres_password,
            port=5433
        )
        return conn

    except psycopg.Error:
        logger.exception("Error connecting to PostgreSQL.")
        return None


def prepare_records(observations, country_code, indicator_code):
    """Validate observations and prepare them for database insertion."""

    records = []

    for obs in observations:
        if not isinstance(obs, dict):
            raise ValueError("Invalid observation: expected a dictionary.")

        try:
            year = int(obs["date"])

            if not START_YEAR <= year <= END_YEAR:
                raise ValueError(f"Year {year} is outside the configured range.")

            value = obs["value"]

            if value is not None:
                value = float(value)

        except (KeyError, TypeError, ValueError) as e:
            raise ValueError(f"Invalid observation: {obs}: {e}") from e

        records.append((country_code, indicator_code, year, value))

    return records


def load_observations(observations, country_code, indicator_code):
    """Load a list of observations into the PostgreSQL database."""

    logger.info(f"Starting load for {country_code} - {indicator_code}")

    # Check whether data extraction was successful
    if observations is None:
        logger.error(
            f"Extraction failed. Nothing to load for {country_code} - {indicator_code}."
        )
        return False

    # Handle cases where extraction returned an empty list
    if not observations:
        logger.warning(
            f"No observations available for {country_code} - {indicator_code}."
        )
        return True

    # Validate observations and prepare database records
    try:
        records = prepare_records(observations, country_code, indicator_code)

    except ValueError:
        logger.exception(
            f"Data validation failed for {country_code} - {indicator_code}."
        )
        return False

    logger.debug(
        f"Prepared {len(records)} records for {country_code} - {indicator_code}"
    )

    # Establish a connection to the PostgreSQL database
    conn = get_postgres_connection()

    if conn is None:
        logger.error(
            f"Database connection failed. Cannot load {country_code} - {indicator_code}."
        )
        return False

    try:
        # Use the connection context manager to manage the transaction
        with conn:
            with conn.cursor() as cur:
                cur.executemany(
                    """
                    INSERT INTO raw_economic_observations
                        (country_code, indicator_code, year, value)
                    VALUES (%s, %s, %s, %s)
                    ON CONFLICT (country_code, indicator_code, year)
                    DO UPDATE SET
                        value = EXCLUDED.value,
                        fetched_at = CURRENT_TIMESTAMP
                    """,
                    records
                )

        logger.info(
            f"Successfully loaded {len(records)} observations "
            f"for {country_code} - {indicator_code}."
        )

    except psycopg.Error:
        logger.exception(
            f"Error loading observations for {country_code} - {indicator_code}."
        )
        return False

    finally:
        conn.close()

    return True
