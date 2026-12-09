# Data Sources — Colombia Atlas AI

## 1. Overview

Colombia Atlas AI uses seven official datasets published by the
Departamento Administrativo Nacional de Estadística (DANE),
Colombia's national statistical authority.

These datasets provide demographic, economic, business,
and socioeconomic information to support market research
and business expansion decisions across Colombia.

All source datasets are processed using Python and Polars
and integrated into a local DuckDB database.

The application supports English and Spanish while preserving original Colombian geographic names and official industry codes. English is the default language, and users can switch to Spanish according to their preferences.

Official DANE website: https://www.dane.gov.co/


## 2. Source Datasets

### 2.1 National Economic Census (CENU 2024)

**Source:** DANE — Censo Económico Nacional Urbano 2024

**Official website:**
https://microdatos.dane.gov.co/index.php/catalog/917

**Local filename:** `db/data/cenu_2024.parquet`

**Original format:** CSV

**Reference year:** 2024

**Original records:** 1,024,548

**Original columns:** 79

**Geographic coverage:** 1,112 geographic areas

**Industry coverage:** 222 industry groups

**Purpose:**

- Measure the number of economic units by municipality.
- Identify industry concentration.
- Analyze local business structures.
- Calculate industry density.
- Calculate location quotients.
- Support market attractiveness analysis.

**Transformations:**

- Convert the original CSV file into Parquet format.
- Preserve geographic and industry codes as strings.
- Aggregate economic units by municipality and CIIU group.
- Validate geographic and industry relationships.
- Preserve unmatched industry codes using separate
  classification labels.

**Final database records:** 23,624

**Limitations:**

- The dataset represents a historical economic census.
- It does not provide real-time business information.
- Economic units are not necessarily equivalent to
  formally registered companies.
- Business counts do not directly measure profitability,
  market demand, or business survival.
- Geographic coverage includes non-municipal areas.
- The public microdata should not be assumed to represent
  every economic unit in Colombia.

**Distribution:**

The original census microdata and its Parquet equivalent
are excluded from Git version control. Users must obtain
the source dataset directly from DANE.


### 2.2 Municipal Population Projections

**Source:** DANE — Proyecciones de Población

**Official website:**
https://www.dane.gov.co/index.php/estadisticas-por-tema/demografia-y-poblacion/proyecciones-de-poblacion

**Local filename:** `db/data/population.xlsx`

**Excel sheet:** `PobMunicipalxÁrea`

**Period:** 2018–2042

**Geographic coverage:** 1,123 geographic areas

**Purpose:**

- Estimate potential market size.
- Analyze population growth.
- Compare municipalities.
- Calculate population-based economic indicators.
- Support future market opportunity assessments.

**Transformations:**

- Standardize column names.
- Remove four records without geographic area information.
- Preserve municipality and department codes.
- Separate geographic reference tables.
- Retain annual population estimates by geographic area.

**Final database records:** 84,225

**Limitations:**

- Future population values are projections, not observed counts.
- Population size does not directly represent consumer demand.
- Geographic boundaries and population estimates may be revised.


### 2.3 Municipal Value Added

**Source:** DANE — Valor Agregado por Municipio

**Official website:**
https://www.dane.gov.co/index.php/estadisticas-por-tema/cuentas-nacionales/cuentas-nacionales-departamentales

**Local filename:** `db/data/value_added.xlsx`

**Excel sheet:** `Cuadro 1`

**Period:** 2011–2024

**Unit:** Billions of Colombian pesos (COP), at current prices

**Geographic coverage:** 1,123 geographic areas

**Purpose:**

- Measure municipal economic activity.
- Compare the economic size of municipalities.
- Calculate value added per capita.
- Analyze historical economic performance.
- Support market attractiveness analysis.

**Transformations:**

- Remove four non-geographic records.
- Standardize column names.
- Convert annual columns into individual year records.
- Convert year values into integers.
- Preserve municipality codes.

**Final database records:** 15,722

**Limitations:**

- Values are expressed at current prices.
- Historical changes include the effects of inflation.
- The 2024 values are provisional.
- Value added per capita measures economic production,
  not individual income or purchasing power.


### 2.4 Industrial Classification (CIIU)

**Source:** DANE — Clasificación Industrial Internacional
Uniforme de Todas las Actividades Económicas

**Classification:** CIIU Revision 4, adapted for Colombia,
2022 version.

**Official website:**
https://www.dane.gov.co/index.php/sistema-estadistico-nacional-sen/normas-y-estandares/nomenclaturas-y-clasificaciones/clasificaciones/clasificacion-industrial-internacional-uniforme-de-todas-las-actividades-economicas-ciiu

**Local filename:** `db/data/ciiu.xlsx`

**Excel sheet:** `CIIU 4 A.C. (2022)`

**Purpose:**

- Provide standardized industry classifications.
- Organize industries into sections, divisions, and groups.
- Connect economic census records with industry descriptions.
- Support interactive industry selection.

**Transformations:**

- Extract the industry classification hierarchy.
- Retain industry group-level records.
- Preserve leading zeros in industry codes.
- Add English translations.
- Create separate placeholder records for unmatched
  census industry codes.

**Official industry groups:** 246

**Additional unmatched classifications:** 2

**Final database records:** 248

**Limitations:**

- Two industry codes in the economic census do not match
  the selected official classification dictionary.
- These codes are preserved as unclassified records.
- English translations are unofficial and have not been
  independently reviewed by DANE.


### 2.5 Municipal Multidimensional Poverty

**Source:** DANE — Medida de Pobreza Multidimensional
de Fuente Censal

**Official website:**
https://www.dane.gov.co/index.php/estadisticas-por-tema/pobreza-y-condiciones-de-vida/pobreza-y-desigualdad/medida-de-pobreza-multidimensional-de-fuente-censal

**Local filename:** `db/data/municipal_poverty.xlsx`

**Excel sheet:** `4_IPM Mpio dominios`

**Reference year:** 2018

**Geographic coverage:** 1,122 geographic areas

**Purpose:**

- Evaluate socioeconomic conditions.
- Identify differences in living standards.
- Provide additional context for market opportunities.
- Support market attractiveness analysis.

**Transformations:**

- Standardize geographic identifiers.
- Rename poverty indicator columns.
- Add the reference year.
- Preserve total, urban, and rural poverty indicators.

**Final database records:** 1,122

**Limitations:**

- The dataset represents socioeconomic conditions in 2018.
- It does not measure current poverty conditions.
- Twenty geographic areas have missing urban poverty values.
- Multidimensional poverty is not equivalent to monetary poverty.
- Poverty indicators should not be interpreted as direct
  measures of consumer spending.


### 2.6 Departmental Socioeconomic Indicators

**Source:** DANE — Pobreza Monetaria Departamental

**Official website:**
https://www.dane.gov.co/estadisticas-por-tema/pobreza-y-condiciones-de-vida/pobreza-monetaria

**Local filename:** `db/data/department_poverty.xlsx`

**Period:** 2021–2025

**Geographic coverage:** 24 department-level geographic areas,
including Bogotá.

**Excel sheets:**

- `Ingpc Act.Met.`
- `Pobreza Monetaria Act.Met.`
- `Gini`

**Indicators:**

- Monthly income per capita (COP).
- Monetary poverty rate (%).
- Gini coefficient.

**Purpose:**

- Evaluate regional purchasing power.
- Analyze regional poverty conditions.
- Understand income inequality.
- Provide socioeconomic context for business decisions.

**Transformations:**

- Extract department-level records.
- Exclude national totals and explanatory notes.
- Standardize department names.
- Match department names with official geographic codes.
- Convert annual columns into individual year records.
- Combine the three indicators using department and year.

**Final database records:** 120

**Limitations:**

- Indicators are available at the department level,
  not the municipality level.
- Department averages may hide important local differences.
- Income values are expressed in nominal Colombian pesos.
- Historical comparisons should consider methodological
  changes documented by DANE.
- These indicators are used as regional context rather than
  direct inputs to the municipal Market Attractiveness Index.


### 2.7 Departmental Labor Market Indicators

**Source:** DANE — Gran Encuesta Integrada de Hogares (GEIH)

**Official website:**
https://www.dane.gov.co/index.php/estadisticas-por-tema-2/informacion-regional/mercado-laboral-por-departamentos

**Local filename:** `db/data/department_labor.xls`

**Excel sheet:** `Departamentos anual`

**Source period:** 2007–2025

**Integrated period:** 2021–2025

**Indicators:**

- Labor force participation rate (%).
- Employment rate (%).
- Unemployment rate (%).

**Purpose:**

- Evaluate regional labor market conditions.
- Provide context about workforce availability.
- Compare employment conditions across departments.
- Support business expansion decisions.

**Transformations:**

- Extract department names and selected labor indicators.
- Convert annual columns into individual year records.
- Match department names with geographic codes.
- Restructure indicators into separate columns.
- Combine labor indicators with socioeconomic indicators
  using department and year.

**Clean labor records:** 437

**Departments matched during processing:** 23

**Limitations:**

- Labor indicators are available at the department level.
- The integrated database contains missing labor indicators
  for Bogotá for 2021–2025.
- Further verification is needed to determine whether these
  missing values result from source coverage or data processing.
- Missing values are preserved rather than replaced with zero.
- Labor indicators provide regional context and are not
  direct inputs to the municipal Market Attractiveness Index.


### 2.8 Original Source Filenames

The original filenames were standardized to simplify
database construction and improve reproducibility.

| Dataset | Original filename | Project filename |
|---|---|---|
| Economic Census | base_anonimizada_categoricas.csv | cenu_2024.parquet |
| Population | PPED-AreaMun-2018-2042_VP.xlsx | population.xlsx |
| Municipal Value Added | anex-PIBDep-ValorAgreMuni-2011-2024p.xlsx | value_added.xlsx |
| Industry Classification | Estructura-detallada-CIIU-4AC-2022.xlsx | ciiu.xlsx |
| Multidimensional Poverty | anexo-censal-pobreza-municipal-2018.xlsx | municipal_poverty.xlsx |
| Departmental Socioeconomic Indicators | anex-PMDepartamental-2025.xlsx | department_poverty.xlsx |
| Departmental Labor Indicators | anex-GEIHDepartamentos-2025.xls | department_labor.xls |

The original economic census CSV was approximately 190 MiB.

After conversion to Parquet, its size was reduced to
approximately 21.23 MiB.

The conversion was validated by comparing the original
and converted datasets. Both contained the same records,
columns, and values.

### 2.9 Municipality Geographic Boundaries

**Source:** DANE — Marco Geoestadístico Nacional 2025 (MGN).

**Geographic data provider:**
https://github.com/ytolosa/mapas-colombia

**Local file:** `db/data/municipality_boundaries.geojson`

**Original filename:** `col_municipios_real_nacional.geojson`

**License:** CC BY 4.0, as stated by the geographic data provider.

**Purpose:** Visualize the geographic distribution of the
Market Attractiveness Index (MAI) across Colombia.

**Dataset characteristics:**

- 1,122 geographic features.
- 1,122 unique geographic identifiers.
- Approximately 2.39 MB in file size.
- Municipality identifier: `divipola_mun`.
- Geographic format: GeoJSON.

**Data integration and validation:**

- Geographic features are matched with analytical records
  using five-character DIVIPOLA municipality codes.
- All 1,112 eligible analytical municipalities were matched.
- Geographic coverage: 100%.
- Missing analytical municipalities: 0.
- Ten additional geographic features are excluded because
  they fall outside the analytical dataset.

**Transformations:**

- Analytical indicators are added to geographic properties.
- Geographic features respond to the selected department.
- MAI scores respond to industry selection and applied weights.
- Original geographic coordinates are preserved.
- Marimo's native Altair component is used to optimize rendering.

**Limitations:**

- Geographic boundaries are simplified for visualization.
- Geographic and analytical datasets have different reference years.
- The map is intended for market analysis, not legal or
  administrative boundary determination.

**Attribution:** DANE, MGN 2025; geographic simplification
by ytolosa/mapas-colombia; analytical visualization by
Colombia Atlas AI.

## 3. English Industry Translations

**Local filename:** `db/data/industry_translations_en.csv`

Colombia Atlas AI is designed for both Spanish-speaking Colombian entrepreneurs and English-speaking users interested in understanding Colombian markets.

The bilingual interface improves accessibility while preserving the original Spanish industry descriptions and official CIIU codes.

The original CIIU industry descriptions are written in Spanish.
English translations were created to improve accessibility.

The translation file contains:

- CIIU section code.
- Original section name.
- CIIU division code.
- Original division name.
- CIIU group code.
- Original group name.
- English section name.
- English division name.
- English group name.

The original Spanish descriptions are preserved alongside
their English translations.

**Translation records:** 248

**Missing English translations:** 0

Translations are unofficial and should not be considered
official DANE classifications.

The original Spanish descriptions and CIIU codes remain
the authoritative classification references.


## 4. Database Construction

The database is constructed using Python, Polars, and DuckDB.

**Database construction script:** `db/build.py`

**Database location:** `db/database.duckdb`

The database contains eight interconnected tables.

| Table | Description | Records |
|---|---|---:|
| departments | Department reference information | 33 |
| municipalities | Municipal geographic reference information | 1,123 |
| population | Annual population estimates and projections | 84,225 |
| value_added | Annual municipal economic activity | 15,722 |
| industries | Industry classifications and translations | 248 |
| business_statistics | Economic units by municipality and industry | 23,624 |
| municipal_poverty | Municipal multidimensional poverty indicators | 1,122 |
| department_indicators | Regional socioeconomic and labor indicators | 120 |
| **Total** | | **126,217** |

The database is generated locally and is not committed
to the GitHub repository.

To construct the database, run:

```bash
uv run python db/build.py
```

The construction script performs data cleaning,
transformations, aggregation, joins, and validation checks.


## 5. Data Quality and Validation

Several validation procedures were implemented to ensure
data consistency and integrity.

### 5.1 Record Count Validation

Record counts are compared before and after transformations
and joins to identify unexpected record loss or duplication.

The original economic census contains 1,024,548 economic units.

After aggregation and integration with the industry
classification table, the total remains 1,024,548.

### 5.2 Geographic Relationship Validation

Geographic codes are used to connect municipalities,
departments, population, economic activity, and poverty data.

All seven database relationship checks passed.

| Relationship | Records before | Records after | Unmatched |
|---|---:|---:|---:|
| Municipalities → Departments | 1,123 | 1,123 | 0 |
| Population → Municipalities | 84,225 | 84,225 | 0 |
| Value Added → Municipalities | 15,722 | 15,722 | 0 |
| Business Statistics → Municipalities | 23,624 | 23,624 | 0 |
| Business Statistics → Industries | 23,624 | 23,624 | 0 |
| Municipal Poverty → Municipalities | 1,122 | 1,122 | 0 |
| Department Indicators → Departments | 120 | 120 | 0 |

These checks confirm that the tested joins preserve records
and that all source records have matching reference records.

They do not imply that every geographic area has complete
coverage across every dataset.

### 5.3 Unmatched Industry Codes

Two industry codes from the economic census did not match
the selected official CIIU classification dictionary.

| Industry code | Economic units |
|---|---:|
| 350 | 3 |
| 7x0 | 24 |
| **Total** | **27** |

Instead of removing these records, separate placeholder
classifications were created.

These records are retained in overall economic unit totals
but are excluded from standard industry selection options.

This approach preserves the original economic census totals
without assigning unsupported industry descriptions.

### 5.4 Missing Values

Known missing values include:

- Twenty missing urban multidimensional poverty values.
- Five missing annual labor participation rates for Bogotá.
- Five missing annual employment rates for Bogotá.
- Five missing annual unemployment rates for Bogotá.

Additionally, some geographic areas in the population
reference table are not covered by the economic census
or municipal poverty datasets.

Missing socioeconomic information is preserved as missing rather than automatically replaced with zero.

When a municipality has no matching economic census records for the selected CIIU group, industry-specific economic unit counts, industry density, and location quotients are represented as zero for analytical purposes.

These zero values indicate the absence of observed economic units in the available census data, not necessarily the absence of the economic activity in the municipality.

### 5.5 Translation Validation

The English translation process was validated by checking:

- Record counts before and after the join.
- Unique industry codes.
- Missing English descriptions.

All 248 industry classification records were preserved,
with no missing English translations.

### 5.6 Database Reproducibility

The database was successfully rebuilt on December 4, 2026, following the removal of the census microdata from Git history.

An additional database rebuild was successfully completed on December 8, 2026, as part of the final application validation process.

Both rebuilds reproduced:

- Eight database tables.
- 126,217 database records.
- 1,024,548 economic units.
- 248 industry classifications.
- Seven successful relationship checks.

The application was also successfully tested without access to the original census microdata, using the previously generated DuckDB database.

When the original census dataset is unavailable, the independent Python verification is reported as not performed.

These results confirm consistent database record counts and relationship validation using the locally available source files.

Reproduction from a completely new installation has not yet been independently tested.

## 6. Data Attribution and Redistribution

All seven original datasets were published by DANE.

Colombia Atlas AI is an independent academic project and
is not affiliated with, endorsed by, or operated by DANE.

The application uses official statistical information to
generate independent analytical indicators and insights.

Official DANE terms and conditions:

https://www.dane.gov.co/index.php/terrminos-y-condiciones-dane

### 6.1 Economic Census Microdata

The original economic census microdata is subject to
source-specific access and redistribution conditions.

As a precaution:

- The original CSV is excluded from Git version control.
- The converted Parquet file is excluded from Git version control.
- The generated DuckDB database is excluded from Git version control.
- Historical references to the census Parquet file were removed
  from the repository's reachable Git history.
- Users must obtain the original census dataset directly from DANE.

The Git history cleanup does not guarantee the removal of
previously downloaded copies or cached historical objects.

### 6.2 Other Source Datasets

The remaining six original datasets are official statistical publications obtained from DANE.

These datasets are currently included in the public GitHub repository to support academic reproducibility.

Their inclusion does not imply unrestricted redistribution rights. Dataset-specific redistribution conditions remain subject to verification.

All original datasets are attributed to DANE, and their official publication pages are documented in Section 2.

### 6.3 Derived Data

Colombia Atlas AI generates aggregated business statistics, economic indicators, market rankings, and AI-assisted insights.

These outputs are analytical transformations of the original datasets.

The GitHub repository is publicly accessible to comply with the academic project requirements. However, the original economic census microdata, its Parquet equivalent, and the generated DuckDB database are excluded from version control.

Permission to publicly distribute census-derived aggregates remains subject to verification before public application deployment.

The application also uses OpenRouter to generate AI-assisted interpretations of selected analytical indicators. Original census microdata is not included in AI prompts. Applicable conditions for sharing derived analytical information with external AI services must also be considered.

Public repository access does not constitute confirmation that all source data redistribution or external processing permissions have been granted.

## 7. General Analytical Limitations

Colombia Atlas AI is designed as a market research and
decision-support tool.

Its results should not be interpreted as guarantees of
business success or investment profitability.

Important limitations include:

- Source datasets have different reference years.
- Geographic coverage varies across datasets.
- Some indicators are historical.
- Population projections contain uncertainty.
- Economic values are expressed in nominal Colombian pesos.
- Industry concentration does not necessarily indicate
  unmet demand or market saturation.
- Economic unit counts do not measure business profitability.
- Department-level indicators may not reflect individual
  municipal conditions.
- The Market Attractiveness Index depends on selected
  indicators, normalization methods, and user-defined weights.
- AI-generated insights may contain errors or incomplete
  interpretations.

Users should combine the application's results with
additional market research, local knowledge, financial
analysis, and professional judgment.


## 8. Data Acquisition and Reproducibility

The following instructions explain how to prepare the
source datasets and construct the database locally.

### Step 1 — Clone the Repository

```bash
git clone https://github.com/antoniollanoa/colombia-atlas-ai.git
cd colombia-atlas-ai
```

The GitHub repository is publicly accessible. The original economic census microdata must be obtained directly from DANE.


### Step 2 — Install Project Dependencies

The project uses `uv` for Python dependency management.

From the project root directory, run:

```bash
uv sync --locked
```


### Step 3 — Obtain the Source Datasets

Download the seven official datasets from the DANE
publication pages listed in Section 2.

Use the original filenames and reference periods listed
in Section 2.8 to identify the appropriate files.

The official publication pages may contain newer versions.
Use the documented versions to reproduce the current database.

If a required source version is no longer available,
contact DANE or consult its official historical publications.


### Step 4 — Prepare the Data Directory

Place the source files inside:

```text
db/data/
```

Rename the Excel files using the standardized filenames
listed in Section 2.8.

The English industry translation file is maintained
as part of the project.


### Step 5 — Convert the Economic Census Dataset

After downloading and extracting the original census
dataset, place the following file inside `db/data/`:

```text
base_anonimizada_categoricas.csv
```

From the project root directory, run:

```bash
uv run python -c "import polars as pl; pl.scan_csv('db/data/base_anonimizada_categoricas.csv', infer_schema=False).sink_parquet('db/data/cenu_2024.parquet', compression='zstd')"
```

This command:

- Reads the original census CSV.
- Preserves column values as strings.
- Preserves leading zeros in geographic and industry codes.
- Converts the dataset into Parquet format.
- Applies Zstandard compression.

Neither the original CSV nor its Parquet equivalent
should be committed to the repository.


### Step 6 — Verify the Data Directory

Before constructing the database, confirm that the
following files are available:

db/
├── build.py
└── data/
    ├── cenu_2024.parquet
    ├── ciiu.xlsx
    ├── department_labor.xls
    ├── department_poverty.xlsx
    ├── industry_translations_en.csv
    ├── municipal_poverty.xlsx
    ├── municipality_boundaries.geojson
    ├── population.xlsx
    └── value_added.xlsx

The municipality boundary file is required for the application's interactive geographic visualization. Its source, attribution, and geographic coverage are documented in Section 2.9.

The geographic boundary and English industry translation files are maintained as part of the project.

The original census CSV may also remain locally in the
data directory, but it is not required after conversion.


### Step 7 — Construct the Database

From the project root directory, run:

```bash
uv run python db/build.py
```

The script generates:

```text
db/database.duckdb
```


### Step 8 — Validate the Database

Review the validation results displayed in the terminal.

Using the documented source versions, the expected
results are:

| Validation metric | Expected result |
|---|---:|
| Database tables | 8 |
| Total database records | 126,217 |
| Economic units | 1,024,548 |
| Business statistics records | 23,624 |
| Industry classifications | 248 |
| Missing English translations | 0 |
| Successful relationship checks | 7/7 |

If the results differ, verify the source dataset versions,
filenames, and data transformations before continuing.

### 8.1 Fresh Installation and Reproducibility Validation

On December 8, 2026, a reproducibility test was conducted using a fresh clone of the public GitHub repository in a separate local directory.

The test was performed without reusing the original virtual environment, generated database, or API credentials.

| Validation | Result |
|---|---|
| GitHub repository clone | Passed |
| Dependency installation using `uv sync --locked` | Passed |
| Python version | 3.14.7 |
| Required library imports | 8/8 successful |
| Census CSV-to-Parquet conversion | Passed |
| Original census records preserved | 1,024,548 |
| Database construction | Passed |
| Database tables | 8 |
| Total database records | 126,217 |
| Database relationship validation | 7/7 passed |
| Missing English industry translations | 0 |
| Fresh database size | 2.51 MiB |
| Application functionality tests | 18/18 passed |
| Application functionality without API credentials | Passed |
| Git protection of sensitive and generated files | Passed |

The reconstructed database reproduced the expected table counts, economic unit totals, relationship validation results, and previously documented missing values.

Using CIIU group 432 and the default Market Attractiveness Index weights, the application also reproduced the following analytical results:

- Cali: MAI score of 31.96.
- Medellín: MAI score of 33.77.

These results demonstrate that the documented installation and database construction procedures are reproducible within the tested Windows environment.

**Validation limitations:** The test reused a previously downloaded official DANE census CSV rather than downloading it again. It was conducted on the developer's computer in an isolated project directory, not on an independent computer. Individual database values were not exhaustively compared. Live AI responses, Linux deployment compatibility, and data redistribution permissions were outside the scope of this test.

### 8.2 Alternative Database Construction Pathway

To reduce deployment storage and processing requirements, an alternative database construction pathway was developed using aggregated economic census statistics.

The `business_statistics.parquet` file contains three columns:

- `municipality_code`
- `ciiu_group`
- `economic_units`

The database construction script prioritizes the original census dataset when available. If the original dataset is unavailable, it can use the aggregated statistics instead. If neither dataset is available, the script raises an informative error.

#### Validation Results

Both construction pathways were tested on December 9, 2026.

| Validation metric | Result |
|---|---:|
| Aggregated records | 23,624 |
| Economic units preserved | 1,024,548 |
| Geographic areas covered | 1,112 |
| Industry groups covered | 222 |
| Aggregated file size | 83,042 bytes |
| Database tables compared | 8 |
| Database records compared | 126,217 |
| Tables with identical schemas and contents | 8/8 |
| Functional application tests passed | 10/10 |

The comparison included every record and column across all eight database tables, independently of physical row order. No differences were detected.

The application was also tested without the original census dataset, confirming that its analytical features remain functional.

#### Limitations

The independent verification against the original census requires access to the original microdata. When this dataset is unavailable, the application reports that the verification was not performed.

The aggregated dataset remains excluded from Git tracking pending clarification of redistribution conditions. Technical equivalence does not establish authorization for public distribution.

Testing was conducted locally on Windows. Production deployment on Render has not yet been validated.


---

**Project:** Colombia Atlas AI

**Tagline:** Explore Markets. Discover Opportunities.

**Institution:** Babson College

**Program:** Master of Science in Business Analytics

**Course:** OIM6301

**Primary data provider:** DANE, Colombia

**Last updated:** December 8, 2026