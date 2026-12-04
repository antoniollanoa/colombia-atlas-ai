# Data Sources — Colombia Atlas AI

## 1. Overview

Colombia Atlas AI uses seven official datasets published by Colombia's National Administrative Department of Statistics (DANE).

These datasets provide demographic, economic, business, and socioeconomic information to support market research and business expansion decisions across Colombia.

## 2. Source Datasets

### 2.1 National Economic Census (CENU 2024)

- **Source:** DANE — Censo Económico Nacional Urbano 2024.
- **Official website:** https://microdatos.dane.gov.co/index.php/catalog/917
- **Local file:** `cenu_2024.parquet`
- **Original records:** 1,024,548.
- **Variables used:** Municipality code and CIIU industry group.
- **Purpose:** Measure economic activity, industry concentration, and business density.
- **Transformation:** The original CSV was converted into Parquet without losing records or columns. Economic units were aggregated by municipality and industry group, resulting in 23,624 records.
- **Limitation:** The census focuses on urban economic activity and does not represent a real-time business registry.

### 2.2 Population Projections

- **Source:** DANE — Proyecciones de Población.
- **Official website:** https://www.dane.gov.co/index.php/estadisticas-por-tema/demografia-y-poblacion/proyecciones-de-poblacion
- **Local file:** `population.xlsx`
- **Period:** 2018–2042.
- **Clean records:** 84,225.
- **Purpose:** Estimate market size, population growth, and geographic distribution.
- **Transformation:** Removed four records with missing geographic area information and standardized column names.
- **Limitation:** Population projections are estimates and may differ from actual future population levels.

### 2.3 Municipal Value Added

- **Source:** DANE — Valor Agregado por Municipio.
- **Local file:** `value_added.xlsx`
- **Period:** 2011–2024.
- **Clean records:** 15,722.
- **Purpose:** Evaluate local economic activity and calculate value added per capita.
- **Transformation:** Removed four non-municipal rows and converted annual columns into individual municipality-year records.
- **Limitation:** Values are expressed in billions of current Colombian pesos. The 2024 figures are provisional. Value added per capita does not represent individual income.

### 2.4 Industry Classification (CIIU)

- **Source:** DANE — Clasificación Industrial Internacional Uniforme, Revision 4, Colombian Adaptation, 2022.
- **Local file:** `ciiu.xlsx`
- **Official industry groups:** 246.
- **Purpose:** Organize economic activities into sections, divisions, and groups.
- **Transformation:** Extracted the hierarchical industry classification and standardized its structure.
- **Limitation:** Two census industry codes could not be matched to the official classification. They were retained as unclassified categories to preserve all economic units.

### 2.5 Municipal Multidimensional Poverty

- **Source:** DANE — Medida de Pobreza Multidimensional de Fuente Censal.
- **Official website:** https://www.dane.gov.co/index.php/estadisticas-por-tema/pobreza-y-condiciones-de-vida/pobreza-y-desigualdad/medida-de-pobreza-multidimensional-de-fuente-censal
- **Local file:** `municipal_poverty.xlsx`
- **Reference year:** 2018.
- **Records:** 1,122.
- **Purpose:** Understand socioeconomic conditions and multidimensional deprivation across municipalities.
- **Limitation:** The dataset contains historical information and 20 missing urban poverty values.

### 2.6 Departmental Socioeconomic Indicators

- **Source:** DANE — Pobreza Monetaria Departamental.
- **Local file:** `department_poverty.xlsx`
- **Period used:** 2021–2025.
- **Records:** 120.
- **Variables used:** Income per capita, monetary poverty rate, and Gini coefficient.
- **Purpose:** Provide regional context on purchasing power, poverty, and income inequality.
- **Transformation:** Combined three statistical tables using department codes and years.
- **Limitation:** Departmental indicators should not be interpreted as municipality-level measurements.

### 2.7 Departmental Labor Market Indicators

- **Source:** DANE — Gran Encuesta Integrada de Hogares (GEIH).
- **Local file:** `department_labor.xls`
- **Available period:** 2007–2025.
- **Period integrated:** 2021–2025.
- **Variables used:** Labor force participation rate, employment rate, and unemployment rate.
- **Purpose:** Provide regional labor market context.
- **Transformation:** Extracted relevant labor indicators and joined them with departmental socioeconomic information.
- **Limitation:** The selected source covers 23 departments. Labor indicators for Bogotá are missing from the integrated table and are retained as null values.

### 2.8 Original and Standardized Filenames

The original DANE files were renamed to simplify database construction and improve reproducibility.

| Original filename | Project filename |
|---|---|
| base_anonimizada_categoricas.csv | cenu_2024.parquet |
| PPED-AreaMun-2018-2042_VP.xlsx | population.xlsx |
| anex-PIBDep-ValorAgreMuni-2011-2024p.xlsx | value_added.xlsx |
| Estructura-detallada-CIIU-4AC-2022.xlsx | ciiu.xlsx |
| anexo-censal-pobreza-municipal-2018.xlsx | municipal_poverty.xlsx |
| anex-PMDepartamental-2025.xlsx | department_poverty.xlsx |
| anex-GEIHDepartamentos-2025.xls | department_labor.xls |

The original census CSV was converted to Parquet using Zstandard compression, reducing its size from approximately 190 MiB to 21.23 MiB.

A comparison between the original and compressed datasets confirmed that all 1,024,548 records, 79 columns, and original values were preserved. The remaining six datasets were renamed without modifying their original contents.

## 3. English Industry Translations

The file `industry_translations_en.csv` contains English translations of the industry sections, divisions, and groups.

The original Spanish descriptions and CIIU codes are preserved.

The English descriptions are unofficial translations created for application accessibility and should not be considered official DANE classifications.

## 4. Database Construction

The Python script `db/build.py` processes the source datasets and creates a DuckDB database containing eight tables.

| Table | Records |
|---|---:|
| business_statistics | 23,624 |
| department_indicators | 120 |
| departments | 33 |
| industries | 248 |
| municipal_poverty | 1,122 |
| municipalities | 1,123 |
| population | 84,225 |
| value_added | 15,722 |
| **Total** | **126,217** |

The database can be rebuilt locally, once the required source files are available, using:

```bash
uv run python db/build.py
```

## 5. Data Quality and Validation

The database construction process includes checks for:

- Duplicate records.
- Missing values.
- Unmatched geographic and industry codes.
- Record counts before and after joins.
- Preservation of economic units.
- Completeness of English industry translations.

All seven database relationship checks passed without unmatched records or unexpected increases in record counts.

All 1,024,548 economic units were preserved during aggregation and industry classification.

## 6. Data Attribution and Redistribution

All original statistical datasets are attributed to DANE.

Colombia Atlas AI is an independent academic project and is not affiliated with or endorsed by DANE.

The original CENU microdata is excluded from active Git tracking because its redistribution is subject to additional conditions.

Public redistribution permissions for source datasets and derived indicators must be reviewed before public deployment.

## 7. General Limitations

- Datasets have different reference years and geographic coverage.
- Economic indicators do not directly measure business profitability or consumer demand.
- Departmental indicators provide regional context rather than municipality-specific estimates.
- Missing observations must not be interpreted as zero.
- Market attractiveness scores are analytical screening tools, not guarantees of business success.
- AI-generated recommendations should support, rather than replace, independent business research and professional judgment.

## 8. Data Acquisition and Reproducibility

To reproduce the database locally:

1. Clone the project repository.
2. Install the project dependencies using `uv sync`.
3. Download the required source datasets from their official DANE websites if they are not already available in the repository.
4. Rename the files according to the standardized filenames listed in Section 2.8.
5. Place the datasets inside the `db/data/` directory.
6. Convert the original CENU CSV file into Parquet format using Polars and Zstandard compression.
7. Run `uv run python db/build.py` to generate the DuckDB database.
8. Review the validation results printed in the terminal.

The original CENU microdata and generated DuckDB database are excluded from active Git tracking.

The English industry translation dictionary is included in the repository to ensure consistent industry descriptions across installations.

Access to restricted source data must comply with DANE's applicable terms and conditions.