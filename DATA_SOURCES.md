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

### 2.1 National Urban Economic Census (CENU 2024)

**Default source:** DANE public results API, module `sectoral_reference_2023`.

**Results portal:** https://censoeconomiconacionalurbano.dane.gov.co/resultados/

**API base:** https://censoeconomiconacionalurbano.dane.gov.co/backend

**Retrieval code:** `db/cenu_api.py`, called by `db/build.py`.

The build retrieves geographic coverage from `GET /api/v1/geography/departments-municipalities` with the module parameter, then requests group-level counts using `POST /api/v1/structural/general` with `module`, `variables: ["ciiu_group"]`, and `variable_filters.municipality_ids`. Requests are batched in groups of 50 with a one-second pause between batches. Geographic and industry codes remain strings. Returned counts are validated against the geography totals; unavailable results are not reconstructed.

| Metric | Validated API snapshot |
|---|---:|
| Module universe | 1,058,881 |
| Geography endpoint areas | 1,122 |
| Areas with reported totals | 1,052 |
| Areas with usable industry counts | 1,049 |
| Areas without usable industry counts | 73 |
| Economic units in geography totals | 1,057,727 |
| Units in three areas with unavailable industry breakdowns | 90 |
| Retrieved economic units | 1,057,637 |
| Unique area-industry combinations | 50,149 |
| Reported industry groups | 240 |
| Selectable classified groups | 237 |

The three areas with reported totals but unavailable industry breakdowns are Villagómez (25871), San José de Miranda (68684), and Tarapacá (91798), each with 30 units. The other 70 areas lack reported totals. Geographic coverage is 93.49% of the 1,122 features; retrieved units represent approximately 99.88% of the module universe. These denominators are distinct.

**Purpose:** Measure reported economic units, industry density, location quotient and market attractiveness. Counts are historical, not a current business register, and do not establish demand, profitability or the absence of competitors. Geographic coverage includes non-municipal areas. The API may change or become unavailable; counts are a validated development snapshot, not guaranteed future results.

**Historical alternative:** The original anonymized CSV (https://microdatos.dane.gov.co/index.php/catalog/917) contained 1,024,548 records, 79 columns, 1,112 geographic areas and 222 industry groups. It was converted losslessly to `db/data/cenu_2024.parquet` and aggregated into 23,624 combinations. These figures describe a different source pathway and should not be treated as equivalent to the API module. Neither raw census file nor the historical aggregate is tracked in Git. The default API build requires none of them.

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

**Additional unmatched classifications:** 3

**Final database records:** 249

**Limitations:**

- Three industry codes in the API results do not match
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

- Match geographic features using five-character DIVIPOLA codes.
- All 1,049 eligible analytical areas match the boundary dataset.
- 73 of 1,122 features lack usable analytical coverage and are displayed in gray.
- National geographic coverage is approximately 93.5%; all eligible areas match a feature.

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

**Translation records:** 248 in the maintained CSV; 249 final database labels including dynamically generated unmatched placeholders.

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
| industries | Industry classifications and translations | 249 |
| business_statistics | Economic units by municipality and industry | 50,149 |
| municipal_poverty | Municipal multidimensional poverty indicators | 1,122 |
| department_indicators | Regional socioeconomic and labor indicators | 120 |
| **Total** | | **152,743** |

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

The API build reconciles 1,057,727 units from geography totals less 90 units in three areas without usable industry breakdowns, yielding 1,057,637 units across 50,149 unique combinations. No duplicate combinations or null counts were observed. Two retrieval runs produced identical results during development. The earlier microdata build preserved 1,024,548 units; it is a separate historical benchmark.

### 5.2 Geographic Relationship Validation

Geographic codes are used to connect municipalities,
departments, population, economic activity, and poverty data.

All seven database relationship checks passed.

| Relationship | Records before | Records after | Unmatched |
|---|---:|---:|---:|
| Municipalities → Departments | 1,123 | 1,123 | 0 |
| Population → Municipalities | 84,225 | 84,225 | 0 |
| Value Added → Municipalities | 15,722 | 15,722 | 0 |
| Business Statistics → Municipalities | 50,149 | 50,149 | 0 |
| Business Statistics → Industries | 50,149 | 50,149 | 0 |
| Municipal Poverty → Municipalities | 1,122 | 1,122 | 0 |
| Department Indicators → Departments | 120 | 120 | 0 |

These checks confirm that the tested joins preserve records
and that all source records have matching reference records.

They do not imply that every geographic area has complete
coverage across every dataset.

### 5.3 Unmatched Industry Codes

| Industry code | Economic units |
|---|---:|
| 0x0 | 1 |
| 350 | 20 |
| 7x0 | 61 |
| **Total** | **82** |

Placeholder classifications preserve these counts in overall totals without assigning unsupported official descriptions. They are excluded from selectable industries.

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

When an eligible area has no matching API records for the selected CIIU group, industry-specific economic unit counts, industry density, and location quotients are represented as zero for analytical purposes.

These zero values indicate the absence of observed economic units in the available census data, not necessarily the absence of the economic activity in the municipality.

### 5.5 Translation Validation

The English translation process was validated by checking:

- Record counts before and after the join.
- Unique industry codes.
- Missing English descriptions.

All 249 final industry classification records have English labels, including generated placeholder labels.

### 5.6 Database Reproducibility

The latest local API build completed successfully with eight tables, 152,743 database records, 1,057,637 economic units, 249 industry classifications and seven successful relationship checks. The verification snapshot is generated alongside the database. The original microdata workflow was previously reproduced in a fresh Windows clone (see Section 8.1). The final API workflow subsequently deployed successfully on Render on December 9, 2026. Runtime functional testing passed on December 15 after upgrading the instance; production database counts were not independently rechecked.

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
- The default API build does not require original census microdata; users choosing the historical raw pathway must obtain it directly from DANE.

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

The default workflow retrieves publicly displayed aggregate statistics directly from the DANE results API rather than distributing a census extract through GitHub. Public accessibility is not confirmation of permission to reuse, redistribute or process the results externally. A clarification request has been sent to DANE; permission remains unresolved and should be confirmed before public deployment. The historical aggregate and verification snapshot are also excluded from Git tracking.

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

### Default API workflow

```bash
git clone https://github.com/antoniollanoa/colombia-atlas-ai.git
cd colombia-atlas-ai
uv sync --locked
uv run python db/build.py
```

The six supporting Excel files, translation CSV and GeoJSON are currently maintained in the repository. If missing, obtain the documented versions from the official pages in Section 2 and use the standardized filenames in Section 2.8. The default build requires internet access to the DANE API but does not require census microdata or an OpenRouter key.

```text
db/
├── build.py
├── cenu_api.py
└── data/
    ├── ciiu.xlsx
    ├── department_labor.xls
    ├── department_poverty.xlsx
    ├── industry_translations_en.csv
    ├── municipal_poverty.xlsx
    ├── municipality_boundaries.geojson
    ├── population.xlsx
    └── value_added.xlsx
```

Generated files: `db/database.duckdb` and `db/data/verification_source.parquet`. Both remain untracked. Review the build output against the latest snapshot: 8 tables, 152,743 rows, 1,057,637 economic units, 50,149 business statistics rows, 249 industry classifications, zero missing English labels and 7/7 relationship checks. Future API revisions may change counts; investigate differences rather than assuming failure or success solely from historical totals.

Launch with `uv run python -m marimo run colombia_atlas.py`. For the live Render deployment and configuration, see README. Public data reuse and external processing permissions remain unresolved.

### Historical raw pathway (optional)

Obtain the original CSV directly from DANE and place it in `db/data/`. Convert it with:

```bash
uv run python -c "import polars as pl; pl.scan_csv('db/data/base_anonimizada_categoricas.csv', infer_schema=False).sink_parquet('db/data/cenu_2024.parquet', compression='zstd')"
```

Set `CENU_DATA_SOURCE=raw` in the shell environment before running the build to select the historical source. Set it to `api` (or remove the override) to return to the default. Neither census file should be committed.

### 8.1 Historical Fresh Installation and Reproducibility Validation (microdata workflow)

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

### 8.2 Historical Aggregate Construction Pathway

To reduce deployment storage and processing requirements, an alternative database construction pathway was developed using aggregated economic census statistics.

The `business_statistics.parquet` file contains three columns:

- `municipality_code`
- `ciiu_group`
- `economic_units`

The current build defaults to the API. Set `CENU_DATA_SOURCE=aggregated` to explicitly select the historical aggregate file, or `raw` for the original Parquet. The historical equivalence test below predates the API migration.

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

The current verification compares SQL totals against a Python sum from the generated verification snapshot. It does not independently validate the original census or API publication. A missing snapshot results in verification not performed.

The aggregated dataset remains excluded from Git tracking pending clarification of redistribution conditions. Technical equivalence does not establish authorization for public distribution.

This historical comparison was conducted locally on Windows. The final API-based application was subsequently deployed on Render. On December 15, 2026, the developer reported all ten production functional checks passed after upgrading from 512 MB to 2 GB RAM. This does not establish concurrent-user capacity or independently verify production database counts.


## 9. Final Market Attractiveness Index Methodology

| Indicator | Default weight | Transformation before min-max scaling |
|---|---:|---|
| Population (2024) | 25% | ln(x) |
| Projected population growth (2024–2030) | 15% | None |
| Value added per capita (2024) | 20% | ln(x) |
| Industry density per 10,000 residents | 10% | ln(1 + x) |
| Location quotient | 15% | ln(1 + x) |
| Multidimensional poverty (2018) | 15% | None; reverse score |

Industry density is reported industry units divided by 2024 population times 10,000. LQ is the local industry share divided by the industry share across covered areas. For each transformed indicator, the score is 100 × (value − minimum) / (maximum − minimum), using all eligible areas. Poverty is scored as 100 minus its normalized value. Constant indicators receive 50 except all-zero industry density or LQ, which receive zero. MAI is the weighted sum of the six scores. Raw values remain unchanged. Departmental indicators are contextual only. Logarithms reduce the influence of extreme values but do not remove all outlier sensitivity. The index is a subjective screening framework, not a validated predictor of demand or profit.

---

**Project:** Colombia Atlas AI

**Tagline:** Explore Markets. Discover Opportunities.

**Institution:** Babson College

**Program:** Master of Science in Business Analytics

**Course:** OIM6301

**Primary data provider:** DANE, Colombia

**Last updated:** December 15, 2026