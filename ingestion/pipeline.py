from ingestion.config import COUNTRIES, INDICATORS
from ingestion.extract import extract_data
from ingestion.load import load_observations
from ingestion.logger import get_logger

logger = get_logger(__name__)


def run_pipeline():
    """Execute the data ingestion pipeline for all country-indicator combinations."""

    # Calculate the total number of batches to be processed
    total_batches = len(COUNTRIES) * len(INDICATORS)

    logger.info(
        f"Starting data ingestion pipeline for {total_batches} "
        "country-indicator combinations."
    )

    # Initialize counters and a list to track failed batches
    failed_batches = []
    successful_batches = 0

    # Iterate through each country
    for country in COUNTRIES:

        # Iterate through each available economic indicator
        for indicator in INDICATORS.keys():

            # Extract observations for the current country and indicator
            observations = extract_data(country, indicator)

            # Check whether data extraction was successful
            if observations is not None:

                # Load the extracted observations into the database
                success = load_observations(observations, country, indicator)

                # Update the success counter if loading was successful
                if success:
                    successful_batches += 1

                # Record and log batches that failed during loading
                else:
                    failed_batches.append((country, indicator))
                    logger.error(
                        f"Failed to process batch: {country} - {indicator}"
                    )

            # Record and log batches where data extraction failed
            else:
                failed_batches.append((country, indicator))
                logger.error(
                    f"Extraction failed for batch: {country} - {indicator}"
                )

    # Log a summary of the pipeline execution
    logger.info(
        f"Pipeline completed. Attempted: {total_batches}, "
        f"Successful: {successful_batches}, "
        f"Failed: {len(failed_batches)}"
    )

    # Check whether any batches failed during execution
    if failed_batches:

        # Log a message indicating that some batches were unsuccessful
        logger.error("Failed to process the following batches:")

        # Log each failed country-indicator combination
        for country, indicator in failed_batches:
            logger.error(f"- {country} | {indicator}")

    # Log a success message if all batches were processed successfully
    else:
        logger.info("All batches processed successfully.")

    # Return a summary containing the pipeline execution results
    return {
        "total_batches": total_batches,
        "successful_batches": successful_batches,
        "failed_batches": failed_batches
    }


if __name__ == "__main__":
    run_pipeline()