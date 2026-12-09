# Colombia Atlas AI

*Explore Markets. Discover Opportunities.*

An interactive, AI-powered market intelligence platform that helps entrepreneurs identify, evaluate, and compare business opportunities across Colombia using official economic, demographic, and business data.

Colombia Atlas AI combines economic analysis, interactive visualizations, a customizable market attractiveness index, and generative artificial intelligence to make complex economic information more accessible and support informed business decisions.

**Author:** Antonio José Llano Aguilar  
**Course:** OIM6301 – Programming for Business Analytics  
**Institution:** Babson College

## Project at a Glance

| Metric | Coverage |
|---|---:|
| Official DANE datasets | 7 |
| Economic census records analyzed | 1,024,548 |
| Municipal geographic areas analyzed | 1,112 |
| Selectable economic activity groups | 220 |
| Relational database tables | 8 |
| AI-powered functionalities | 3 |
| Supported languages | English and Spanish |

## Key Features

- **Market Explorer:** Identify attractive markets through a customizable Market Attractiveness Index (MAI), interactive rankings, charts, and geographic visualizations.
- **Municipality Profile:** Explore demographic, economic, business, and socioeconomic indicators.
- **Municipality Comparison:** Compare two municipalities to evaluate their relative strengths and limitations.
- **AI Business Advisor:** Generate personalized market intelligence reports grounded in economic data.
- **AI Chatbot:** Ask follow-up questions and explore the implications of market indicators.
- **AI Industry Finder:** Identify relevant CIIU economic activity classifications based on a business description.
- **Bilingual Interface:** Explore the application in English or Spanish.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development and analytical calculations |
| Polars | Data cleaning, transformation, and aggregation |
| DuckDB and SQL | Relational database and analytical queries |
| Marimo | Reactive and interactive application interface |
| Altair | Interactive charts and geographic visualizations |
| OpenRouter | Generative AI integration |
| uv | Dependency and environment management |
| GitHub | Version control and project documentation |

## Data Sources

The application uses official datasets from Colombia's National Administrative Department of Statistics (DANE).

Detailed information about data acquisition, processing, coverage, attribution, and limitations is available in [DATA_SOURCES.md](DATA_SOURCES.md).

**Disclaimer:** Colombia Atlas AI is a preliminary market research and decision-support tool. It does not predict business profitability, guarantee business success, or replace professional market research.

---

## The Plan

### Motivation and Target User

As a Colombian economist, I am interested in using data analytics and artificial intelligence to make economic information more accessible and support business decision-making.

Colombia Atlas AI is designed for entrepreneurs and business owners interested in starting or expanding a business in Colombia.

My initial tester will be a business owner based in Cali whose company sells, repairs, and maintains air conditioning equipment. He is interested in expanding into other Colombian markets.

### Business Question

Which municipalities in Colombia should entrepreneurs consider when starting or expanding a business, and what economic evidence supports their decisions?

### Product Functionality

The application will have four main components:

- **Market Discovery:** Rank municipalities based on a customizable Market Attractiveness Index (MAI).
- **Market Explorer:** Explore the economic and business characteristics of individual municipalities.
- **Market Comparison:** Compare municipalities through economic indicators, tables, and charts.
- **AI Business Advisor:** Generate personalized market analysis, potential opportunities, risks, and recommendations for further research.

Users will select their business objective, economic activity (CIIU section, division, or group), municipalities, and indicator weights. They can also describe their business idea to receive personalized AI insights.

### Data Sources

The application will use seven official datasets from Colombia's National Administrative Department of Statistics (DANE).

| Dataset | Period |
|---|---|
| [National Urban Economic Census (CENU)](https://microdatos.dane.gov.co/index.php/catalog/917) | 2024 census |
| [Municipal population projections](https://www.dane.gov.co/index.php/estadisticas-por-tema/demografia-y-poblacion/proyecciones-de-poblacion) | 2018–2042 |
| Municipal value added | 2011–2024 |
| [CIIU economic classification](https://www.dane.gov.co/index.php/sistema-estadistico-nacional-sen/normas-y-estandares/nomenclaturas-y-clasificaciones/clasificaciones/clasificacion-industrial-internacional-uniforme-de-todas-las-actividades-economicas-ciiu) | 2022 |
| [Municipal multidimensional poverty](https://www.dane.gov.co/index.php/estadisticas-por-tema/pobreza-y-condiciones-de-vida/pobreza-y-desigualdad/medida-de-pobreza-multidimensional-de-fuente-censal) | 2018 |
| Departmental income, poverty, and inequality | 2021–2025 |
| Departmental labor market indicators | 2007–2025 |

Initial data exploration identified 1,024,548 unique economic unit records across 1,112 municipal geographic codes, 19 CIIU sections, 82 divisions, and 222 groups.

Python will clean, aggregate, and load these datasets into DuckDB. Exact download links and dates will be documented during development.

### Database Structure

| Table | Content |
|---|---|
| `departments` | Departmental information |
| `municipalities` | Municipal information |
| `industries` | CIIU classifications |
| `business_statistics` | Economic units by municipality and industry |
| `population` | Population and projections |
| `value_added` | Municipal economic production |
| `municipal_poverty` | Multidimensional poverty |
| `department_indicators` | Income, poverty, inequality, and employment |

The tables will connect through municipal, departmental, and CIIU codes.

SQL joins will combine business statistics with geographic, demographic, and economic information to calculate market indicators and compare municipalities.

### Market Attractiveness Index (MAI)

The MAI will rank municipalities using the following proposed indicators and default weights:

| Indicator | Weight |
|---|---:|
| Population | 25% |
| Projected population growth (2024–2030) | 15% |
| Value added per capita | 20% |
| Industry density | 10% |
| Location Quotient (LQ) | 15% |
| Multidimensional poverty | 15% |
| **Total** | **100%** |

The indicators will be normalized to a scale from 0 to 100 using Min-Max Normalization, subject to validation. The final score will be calculated as a weighted sum.

Users will be able to customize the weights according to their business objectives.

The index will support preliminary market research rather than predict business profitability or success.

### The AI Step

Using OpenRouter, the AI model will receive the user's business description, selected industry, economic indicators, and MAI results.

It will generate a personalized report explaining market conditions, potential opportunities, risks, and recommended next steps.

The AI will help users interpret complex economic information. All numerical calculations will be performed independently using Python and SQL.

### Development Plan

1. Collect, clean, and validate the official datasets.
2. Build the relational database using DuckDB.
3. Develop SQL queries and calculate the MAI.
4. Build the interactive Marimo interface and Altair visualizations.
5. Integrate the AI-generated market analysis.
6. Verify the results independently using Python.
7. Conduct user testing and implement improvements.
8. Deploy the application on Render.

### Technology Stack

Python, Polars, DuckDB, SQL, Marimo, Altair, OpenRouter, Render, GitHub, and uv.

### Limitations

The application uses historical data and population projections, not real-time market information. Departmental indicators will provide regional context rather than municipal estimates.

Industry concentration does not necessarily indicate unmet demand, and the MAI does not guarantee business success.

## How to Use It

### Access the Application

- **Live application:** Pending deployment on Render.
- **Walkthrough video:** Pending recording.
- **GitHub repository:** [Colombia Atlas AI](https://github.com/antoniollanoa/colombia-atlas-ai)

### Running the Application Locally

#### Prerequisites

- Git
- Python 3.14
- [uv](https://docs.astral.sh/uv/getting-started/installation/)
- An OpenRouter API key (optional, required only for AI-powered features)

#### Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/antoniollanoa/colombia-atlas-ai.git
   cd colombia-atlas-ai
   ```

2. Install the project dependencies:

   ```bash
   uv sync --locked
   ```

3. Obtain the required datasets by following the instructions in [DATA_SOURCES.md](DATA_SOURCES.md).

   The original CENU dataset is not distributed through this repository.

4. Build the DuckDB database:

   ```bash
   uv run python db/build.py
   ```

5. To enable AI-powered features, create a `.env` file in the project's root directory containing your OpenRouter API key:

   ```text
   OPENROUTER_API_KEY=your_api_key_here
   ```

   Never share or commit your API key. The `.env` file is excluded from version control.

6. Launch the application:

   ```bash
   uv run python -m marimo run colombia_atlas.py
   ```

   The application will open in your web browser.

The analytical features remain available without an API key. However, the AI Business Advisor, AI Chatbot, and AI Industry Finder require a valid OpenRouter API key.

### Using the Application

#### 1. Configure Your Market Research

- Select your preferred language: English or Spanish.
- Choose your business objective: starting a new business, expanding an existing business, or conducting market research.
- Select your economic activity using the CIIU section, division, and group filters.
- If you are unfamiliar with the CIIU classification, use the AI Industry Finder to identify potentially relevant economic activities.
- Select a department and a primary municipality.
- Optionally, enable municipality comparison and select a second municipality.
- Customize the Market Attractiveness Index (MAI) weights according to your business priorities. The weights must total 100%.

#### 2. Explore Market Opportunities

Use the Market Explorer to identify attractive municipalities for your selected economic activity. Explore interactive rankings, economic indicators, charts, and the geographic distribution of market attractiveness.

#### 3. Analyze a Municipality

Open the Municipality Profile tab to examine demographic trends, economic performance, industry concentration, socioeconomic conditions, and the individual contributions to the municipality's MAI score.

#### 4. Compare Municipalities

Enable the comparison option to evaluate two municipalities side by side. Compare their economic, demographic, industry, and socioeconomic indicators to identify relative strengths and limitations.

#### 5. Generate AI-Powered Insights

Open the AI Advisor tab, optionally describe your business, and generate a personalized market intelligence report based on your selected configuration and economic indicators.

Use the AI Chatbot to ask follow-up questions and further explore the implications of your market research.

### Example Use Case

Consider a business owner in Cali who wants to expand an air conditioning installation and maintenance business into another Colombian municipality.

The owner can:

1. Select "Expand an existing business" as the business objective.
2. Use the AI Industry Finder to identify relevant economic activities.
3. Select CIIU group 432 as a potential classification for installation-related activities.
4. Explore the national market attractiveness rankings.
5. Select Cali as the primary municipality and Medellín as the comparison municipality.
6. Compare their population, economic performance, industry density, and industry concentration.
7. Generate an AI report to identify potential opportunities, risks, and areas requiring further research.

The results provide a starting point for evaluating expansion opportunities rather than a definitive investment recommendation.

### Important Considerations

- The application uses historical economic data and population projections.
- MAI scores are relative to the analyzed municipalities and depend on the selected industry and indicator weights.
- AI-generated insights should be critically evaluated and independently verified.
- Do not enter confidential business or personal information into the AI features.
- Additional market research is recommended before making business or investment decisions.

## The Person Who Tried It

*Pending user testing.*

A business owner from Cali in the air conditioning industry will test the application to explore potential markets for expansion. His questions, feedback, and resulting improvements will be documented here.

## How I Know These Numbers Are Right

### Independent Verification

To verify the accuracy of the economic unit counts, I implemented two independent calculations using different data representations and computational approaches.

- **SQL approach:** Calculate the total number of economic units for the selected CIIU group using the aggregated `business_statistics` table in DuckDB.
- **Python approach:** Independently count the original economic census records for the same CIIU group using Polars and the original CENU dataset, without relying on the aggregated database table.

### SQL Calculation

```python
verification_sql_df = con.sql(
    """
    SELECT
        SUM(economic_units) AS total_economic_units
    FROM business_statistics
    WHERE ciiu_group = ?
    """,
    params=[selected_ciiu_group]
).pl()
```

The query sums the economic units across all geographic areas for the selected economic activity. Parameter binding allows the selected CIIU group to be passed safely into the SQL query.

### Independent Python Calculation

```python
verification_path = Path("db/data/cenu_2024.parquet")

if verification_path.exists():
    verification_cenu = pl.scan_parquet(verification_path)

    verification_python_total = (
        verification_cenu
        .filter(pl.col("ciiu_group") == selected_ciiu_group)
        .select(pl.len())
        .collect()
        .item()
    )
else:
    verification_cenu = None
    verification_python_total = None
```

The Python calculation reads the original census records, filters them by the selected CIIU group, and counts the matching observations.

Because this calculation does not use the aggregated DuckDB table, it provides an independent check of the data aggregation process.

### Verification Results

The verification was successfully tested using different economic activities.

| CIIU Group | SQL Result | Python Result | Difference | Status |
|---|---:|---:|---:|---:|
| 432 | 396 | 396 | 0 | Passed |
| 024 | 102 | 102 | 0 | Passed |

Both approaches produced identical results for the tested economic activities.

The verification is reactive, meaning that it automatically recalculates when the user selects a different CIIU group.

If the original CENU dataset is unavailable, the application reports that verification was not performed rather than incorrectly reporting a successful result.

### Additional Data Quality Checks

Beyond the independent verification, I implemented additional validation checks during database construction and application development.

| Validation | Result |
|---|---|
| Original CENU records | 1,024,548 |
| Economic units after aggregation | 1,024,548 |
| Economic units lost during aggregation | 0 |
| Unique municipality-industry combinations | 23,624 |
| Duplicate municipality-industry combinations | 0 |
| Database relationship checks passed | 7 of 7 |
| Unmatched records in final relationship checks | 0 |
| Missing English industry translations | 0 |
| Database tables | 8 |
| Total database records | 126,217 |

The database was also rebuilt successfully to confirm that the data preparation process is reproducible in the local development environment.

Known missing values and classification limitations were retained and documented rather than replaced with unsupported estimates.

### Verification Limitations

These checks provide evidence that the economic census aggregation and database relationships are consistent. However, they do not guarantee that the original source data is free from errors or that the Market Attractiveness Index predicts business success.

The MAI is a transparent, customizable analytical framework based on selected economic indicators and user-defined weights. Its results should be interpreted as relative measures of market attractiveness.

All numerical calculations are performed using Python and SQL. The AI model is responsible for interpreting the calculated results rather than generating the underlying numerical indicators.

Additional information about data validation, transformations, and limitations is available in [DATA_SOURCES.md](DATA_SOURCES.md).

#### Reproducibility Validation

A fresh installation test was completed on December 8, 2026, using a separate clone of the public GitHub repository.

The application environment and database were successfully reconstructed, reproducing all eight database tables, 126,217 database records, and 1,024,548 economic units.

All seven database relationship checks and all 18 application functionality tests passed. The application also reproduced previously calculated Market Attractiveness Index scores and remained operational without AI API credentials.

Additional validation details and testing limitations are documented in [DATA_SOURCES.md](DATA_SOURCES.md).


## Your SQL Join and Your AI Step

### SQL Joins

Colombia Atlas AI uses DuckDB as its relational database. The eight database tables are connected through standardized municipal, departmental, and CIIU classification codes.

SQL joins combine information from multiple official datasets to construct a comprehensive analytical profile for each municipality.

One of the main SQL queries combines municipal indicators with industry-specific economic unit counts, industry density, and Location Quotient (LQ).

```python
mai_indicators_df = con.sql(
    """
    SELECT
        m.*,
        COALESCE(b.economic_units, 0) AS industry_economic_units,
        COALESCE(d.industry_density, 0) AS industry_density,
        COALESCE(l.location_quotient, 0) AS location_quotient
    FROM municipal_indicators_df AS m
    LEFT JOIN municipality_industry_df AS b
        ON m.municipality_code = b.municipality_code
        AND b.ciiu_group = ?
    LEFT JOIN industry_density_df AS d
        ON m.municipality_code = d.municipality_code
        AND d.ciiu_group = ?
    LEFT JOIN location_quotient_df AS l
        ON m.municipality_code = l.municipality_code
        AND l.ciiu_group = ?
    ORDER BY m.municipality_name
    """,
    params=[
        selected_ciiu_group,
        selected_ciiu_group,
        selected_ciiu_group
    ]
).pl()
```

The query combines four analytical datasets:

| Dataset | Purpose |
|---|---|
| `municipal_indicators_df` | Geographic, demographic, economic, poverty, and total economic unit indicators |
| `municipality_industry_df` | Economic unit counts for the selected industry |
| `industry_density_df` | Industry economic units per 10,000 inhabitants |
| `location_quotient_df` | Relative industry concentration |

The `LEFT JOIN` operations preserve all 1,112 eligible municipal geographic areas, including those without observed economic units in the selected industry.

The `COALESCE` function replaces missing industry-specific results with zero when no matching economic units are observed in the census. This does not necessarily mean that the economic activity is absent from the municipality.

Parameter binding through `?` placeholders allows the application to dynamically filter the selected CIIU group without directly inserting user-controlled values into the SQL statement.

The resulting dataset contains 1,112 rows and 12 columns. It provides the foundation for calculating the Market Attractiveness Index and generating market rankings.

**SQL reference:** [colombia_atlas.py](colombia_atlas.py), cell defining `mai_indicators_df`.

### The AI Step

The application integrates generative artificial intelligence through OpenRouter to help entrepreneurs interpret economic information and translate analytical results into practical business insights.

The AI Business Advisor receives structured analytical context containing:

- The user's business objective and optional business description.
- The selected CIIU economic activity.
- Municipal demographic and economic indicators.
- Municipal and departmental socioeconomic indicators.
- Market Attractiveness Index results, methodology, and indicator weights.
- Top-ranked market opportunities.
- Municipality comparison results, when enabled.

This information is organized into a structured Python dictionary and converted into JSON before being included in the AI prompt.

The AI model generates a personalized market intelligence report covering:

1. Executive summary.
2. Market opportunities.
3. Competitive landscape.
4. Market attractiveness assessment.
5. Risks and challenges.
6. Alternative markets.
7. Municipality comparison, when applicable.
8. Strategic recommendations.
9. Data limitations.

The system prompt instructs the AI to ground its analysis in the supplied data, avoid inventing statistics, acknowledge missing information, distinguish historical observations from projections, and avoid unsupported claims about market demand or business profitability.

The AI model does not calculate the underlying economic indicators or determine the MAI rankings. These calculations are performed independently using Python and SQL.

The purpose of AI is to make the analytical results easier to understand and help users identify relevant questions, potential opportunities, and areas requiring further investigation.

**AI references:** [colombia_atlas.py](colombia_atlas.py), cells defining `ai_analytical_context`, `ai_system_prompt`, `ai_user_prompt`, and `generate_ai_report`.

### Why AI Adds Value

Traditional dashboards allow users to explore economic indicators but often require prior analytical knowledge to interpret them.

Colombia Atlas AI combines quantitative analysis with personalized explanations, helping entrepreneurs understand what the indicators mean in the context of their specific business objectives.

This makes economic information more accessible while preserving the transparency of the underlying calculations.

AI-generated recommendations are intended to support preliminary market research, not replace professional judgment or independent business research.

## The Verification Question

### Identifying and Correcting a Database Construction Issue

During the development of Colombia Atlas AI, I used AI assistance to develop Python code that cleans, transforms, and loads the official DANE datasets into DuckDB.

One important issue emerged when rebuilding the database after modifying the data preparation process.

The original approach used Python DataFrames with names that matched the corresponding DuckDB tables. Although this approach could work during the initial database construction, it created a potential problem when rebuilding an existing database.

DuckDB could resolve the referenced name to an existing database table instead of the updated Python DataFrame. Consequently, the database could retain outdated information rather than reflect the latest data transformations.

### How I Corrected the Issue

To resolve this problem, I explicitly registered the Python DataFrames using temporary names that differed from the destination table names.

For example, the population table is created using the following approach:

```python
con.register("population_source", population)

con.execute("""
    CREATE OR REPLACE TABLE population AS
    SELECT *
    FROM population_source
""")

con.unregister("population_source")
```

The corrected approach consists of three steps:

1. Register the updated Python DataFrame as a temporary DuckDB data source.
2. Create or replace the destination table using the explicitly registered source.
3. Unregister the temporary source after the operation is complete.

This removes the ambiguity between the existing database table and the updated Python DataFrame.

### How I Verified the Correction

I applied this approach throughout the database construction process and rebuilt the database.

I verified that:

- All eight database tables were successfully created.
- The total number of economic units remained 1,024,548.
- All seven database relationship checks passed.
- No unexpected records were lost during the validated joins.
- The database contained 126,217 records across its eight tables.
- Subsequent database rebuilds produced consistent table counts and validation results.

### What I Learned

This experience demonstrated that code can execute successfully without necessarily producing the intended result.

I learned that understanding how DuckDB resolves table names is important when combining Python DataFrames with persistent database tables. Explicitly registering data sources makes the database construction process clearer and more reliable.

It also reinforced the importance of independently reviewing AI-generated code, testing assumptions, and validating analytical results instead of relying exclusively on successful execution.

**Code reference:** [db/build.py, lines 105–112](db/build.py#L105-L112), demonstrating explicit DataFrame registration and database table creation.

## Going Further

After completing the core analytical functionality, I implemented four additional features to improve the application's usability, accessibility, and business value.

### 1. AI Industry Finder

**Status:** Successfully implemented.

One challenge entrepreneurs may face when using economic data is identifying the official CIIU classification that corresponds to their business activities.

The AI Industry Finder allows users to describe their business in natural language and receive up to three relevant CIIU group recommendations, accompanied by explanations.

The AI receives a structured list of 220 selectable economic activity groups. Its recommendations are validated against the available classifications to prevent unsupported industry codes from being presented to users.

The feature was tested using different business descriptions, including air conditioning services, restaurants, software development, fitness centers, and coffee production.

This functionality makes the application more accessible to entrepreneurs who are unfamiliar with official economic classifications.

**Code reference:** [colombia_atlas.py](colombia_atlas.py), cells defining `industry_finder_context` and `validate_industry_recommendations`.

### 2. Interactive Geographic Visualization

**Status:** Successfully implemented.

I integrated an interactive municipal map using GeoJSON geographic boundaries and Altair.

The map allows users to visualize the geographic distribution of Market Attractiveness Index scores across Colombia.

Its main functionalities include:

- Color gradients representing relative market attractiveness.
- Interactive tooltips displaying municipal and economic indicators.
- Geographic filtering by department.
- Highlighting the primary and comparison municipalities.
- Support for comparisons between municipalities located in different departments.

During development, I validated that all 1,112 geographic areas included in the market analysis could be matched to the geographic boundary dataset.

The map complements the numerical rankings by helping users identify geographic patterns and explore potential markets spatially.

**Code reference:** [colombia_atlas.py](colombia_atlas.py), cells defining `market_map_df`, `market_map_geojson`, and `market_opportunity_map`.

### 3. Interactive AI Chatbot

**Status:** Successfully implemented.

The AI Business Advisor generates a structured market intelligence report. However, entrepreneurs may have additional questions that are not addressed directly in the initial report.

To support further exploration, I implemented an interactive AI Chatbot that allows users to ask follow-up questions about their selected markets, industries, and economic indicators.

The chatbot receives the current analytical context and uses conversation history to support more personalized discussions.

Users can ask questions about market attractiveness, industry concentration, municipality comparisons, potential business risks, and additional research requirements.

The chatbot is instructed to ground its responses in the available data, acknowledge limitations, and avoid unsupported numerical or business claims.

This functionality transforms the application from a traditional analytical dashboard into a conversational decision-support tool.

**Code reference:** [colombia_atlas.py](colombia_atlas.py), cells defining `chatbot_system_prompt`, `generate_chatbot_response`, and `business_chatbot`.

### 4. Bilingual Interface

**Status:** Successfully implemented.

Although the application was initially developed in English, its primary target audience includes Colombian entrepreneurs and business owners.

To improve accessibility, I implemented bilingual support in English and Spanish.

The language selection affects:

- Application navigation and instructions.
- Market configuration controls.
- Economic indicator labels.
- Tables, charts, and geographic visualizations.
- AI-generated reports and chatbot responses.
- AI Industry Finder recommendations.
- Application warnings and error messages.

The application uses a shared translation function while preserving consistent internal variable names and analytical calculations.

English remains the default language, while users can switch to Spanish according to their preferences.

This improvement makes the application more accessible to its intended audience while maintaining its suitability for an international academic and professional environment.

**Code reference:** [colombia_atlas.py](colombia_atlas.py), cells defining `language_selector` and `translate`.

### Summary of Additional Functionality

| Feature | Original Plan | Final Status |
|---|---|---|
| AI Industry Finder | Proposed | Implemented and locally tested |
| Interactive Geographic Visualization | Proposed | Implemented and locally tested |
| Interactive AI Chatbot | Proposed | Implemented and locally tested |
| Bilingual Interface | Additional improvement | Implemented and locally tested |

These additional functionalities extend Colombia Atlas AI beyond its original core requirements and contribute to a more accessible, interactive, and practical market intelligence platform.

### Future Development

Potential future improvements include:

- Incorporating additional economic datasets and more recent observations.
- Expanding industry-specific market indicators.
- Developing more advanced market attractiveness methodologies.
- Conducting additional user testing with entrepreneurs from different industries.
- Allowing users to export personalized market intelligence reports.

These improvements remain outside the scope of the current implementation.