# Europe's Economic Divergence

## Project Overview

This project investigates how the economic development of selected European countries has evolved since 1995, with a particular focus on the differences between Poland, Greece, and other European economies.

Using economic indicators from the World Bank Open Data API, the project aims to explore differences in economic performance, investment, labour markets, public debt, energy, industrial structure, and technological development.

Beyond the economic analysis, this project is designed to demonstrate a practical data engineering workflow: extracting data from external sources, loading and managing it in a relational database, transforming it into structured datasets, and preparing it for analytical use.

## Motivation and Research Question

European countries have experienced different economic trajectories over the past three decades.

Poland's economic development provides an interesting case to investigate alongside countries such as Greece, Czechia, Estonia, France, and Germany. These countries offer different economic structures and development experiences that can help provide context for understanding economic divergence.

The central research question is:

**How did the economic development of Poland differ from Greece and other selected European countries between 1995 and the latest available year, and which economic indicators help explain these differences?**

The project aims to move beyond comparing GDP alone and examine the economic factors that may contribute to different development paths.

## Scope

### Countries

The project covers six European countries:

| Country | Code |
|---|---|
| Poland | POL |
| Greece | GRC |
| Czechia | CZE |
| Estonia | EST |
| France | FRA |
| Germany | DEU |

### Time Period

1995 to the latest available year in the source data.

Not every indicator has complete annual coverage. Missing observations will be preserved rather than treated as zero or artificially filled.

### Economic Indicators

The indicators are grouped into seven categories:

- **Economic performance:** GDP per capita (PPP) and GDP growth.
- **Labour market:** Unemployment.
- **Investment and trade:** Foreign direct investment, gross capital formation, and exports.
- **Debt:** Central government debt, external debt, and debt service.
- **Energy:** Energy imports, renewable energy consumption, and fossil fuel energy consumption.
- **Economic structure:** Sectoral value added and employment in agriculture, industry, and services.
- **Technology and innovation:** Research and development expenditure, high-technology exports, ICT exports, patents, scientific publications, and researchers in R&D.

These indicators provide different perspectives on economic development, structural change, and productive capacity.

## Data Source

The project uses the **World Bank Open Data API** as its primary data source.

Data is retrieved at the country-indicator-year level. Each observation contains:

- Country code
- Indicator code
- Year
- Observed value
- Data retrieval timestamp

The source data is initially retained in a raw database layer before being transformed and organized for analytical use.

## Technical Architecture

The project is being developed incrementally, starting with a simple and maintainable data engineering pipeline. Both the architecture and the database design are expected to evolve as the project grows.

The initial workflow consists of:

1. **Extraction:** Python retrieves economic observations from the World Bank API.
2. **Loading:** Extracted observations are loaded into PostgreSQL.
3. **Storage:** A raw data layer preserves source observations.
4. **Transformation and modelling:** dbt will be used to clean, validate, transform, and organize data into structured analytical models.
5. **Analysis:** The resulting datasets will support economic comparisons and visualizations.


### Architecture Overview

The following diagram illustrates the planned architecture and the main data flow of the project.

```mermaid
flowchart TD
    A[World Bank Open Data API] --> B[Python Ingestion]

    B --> C[(PostgreSQL)]

    C --> D[Raw Data Layer]

    D --> E[dbt Transformations]

    E --> F[Staging Layer]
    F --> G[Data Warehouse]

    G --> H[Data Marts]
    H --> I[Analytics and Visualization]
```

### Database Development

The initial database consists of a raw observations table. This is a starting point rather than the intended final database design.

As the project develops, the database may evolve to include:

- Dedicated schemas for raw, staging, intermediate, and analytical data.
- Dimension and fact tables.
- Additional intermediate transformation models.
- Analytical data marts designed to support specific research questions.
- Data quality checks and validation rules.
- Metadata and data lineage where useful.

The goal is to develop a well-structured and maintainable analytical data platform, rather than simply storing API responses in a database.
### Database Development

The initial database consists of a raw observations table. This is a starting point rather than the intended final database design.

As the project develops, the database may evolve to include:

- Dedicated schemas for raw, staging, intermediate, and analytical data.
- Dimension and fact tables.
- Additional intermediate transformation models.
- Analytical data marts designed to support specific research questions.
- Data quality checks and validation rules.
- Metadata and data lineage where useful.

The goal is to develop a well-structured and maintainable analytical data platform, rather than simply storing API responses in a database.

### Technology Stack

**Current technologies**
- Python
- World Bank Open Data API
- PostgreSQL
- Docker and Docker Compose
- Git and GitHub

**Planned technologies**
- dbt Core for data transformation and modelling.

**Potential future additions**
- Apache Airflow for workflow orchestration and scheduling.
- GitHub Actions for CI/CD.
- Automated data quality testing and monitoring.
- Streamlit or another visualization framework for presenting analytical results.
- Additional tools and technologies where they provide meaningful improvements to the architecture.

Technology choices will evolve according to the project's requirements and learning objectives rather than being included simply for the sake of using more tools.

## Project Goals

The project has two complementary goals.

### Economic Research

- Compare the economic trajectories of selected European countries.
- Identify differences in growth, investment, employment, debt, and economic structure.
- Explore indicators that may help explain economic divergence.
- Investigate relationships between economic indicators and structural changes over time.

### Data Engineering

- Build a reproducible and maintainable data pipeline.
- Implement reliable extraction and database loading.
- Design and evolve an appropriate relational data model.
- Develop data transformations and analytical models.
- Implement data quality checks and validation.
- Explore workflow orchestration, automation, and monitoring as the project evolves.
- Apply version control, documentation, and software development best practices.

## Project Status

The project is under development.

**Completed**
- Initial project scope and indicator selection.
- PostgreSQL environment configured with Docker Compose.
- Raw observations table created.
- World Bank API connectivity tested.
- Python extraction logic implemented.
- Country and indicator configuration established.

**Next steps**
- Implement database loading and upsert logic.
- Integrate extraction and loading into one pipeline.
- Add automated data quality checks.
- Introduce dbt staging and analytical models.
- Evolve the database structure as analytical requirements become clearer.
- Develop visualizations and analytical findings.

---

*This project is developed as a portfolio project to demonstrate practical data engineering skills through a real-world economic data use case.*