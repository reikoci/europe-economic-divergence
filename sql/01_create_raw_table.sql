CREATE TABLE raw_economic_observations (
    country_code VARCHAR(3) NOT NULL,
    indicator_code VARCHAR(50) NOT NULL,
    year INTEGER NOT NULL,
    value NUMERIC,
    fetched_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,

    PRIMARY KEY (country_code, indicator_code, year)
);