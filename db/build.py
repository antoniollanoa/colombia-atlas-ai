
from pathlib import Path

import duckdb
import polars as pl
import os
from cenu_api import fetch_business_statistics


# ============================================================
# 1. DATABASE CONFIGURATION
# ============================================================

DB_DIR = Path(__file__).resolve().parent
DATA_DIR = DB_DIR / "data"
DB_PATH = DB_DIR / "database.duckdb"

verification_source_path = DATA_DIR / "verification_source.parquet"

verification_source_path.unlink(missing_ok=True)

con = duckdb.connect(str(DB_PATH))


# ============================================================
# 2. LOAD AND CLEAN POPULATION DATA
# ============================================================

population_raw = pl.read_excel(
    DATA_DIR / "population.xlsx",
    sheet_name="PobMunicipalxÁrea",
    read_options={"header_row": 7}
)

population_clean = population_raw.rename({
    "DP": "state_code",
    "DPNOM": "state_name",
    "MPIO": "municipality_code",
    "DPMP": "municipality_name",
    "AÑO": "year",
    "ÁREA GEOGRÁFICA": "geographic_area",
    "TOTAL": "population"
}).filter(
    pl.col("geographic_area").is_not_null()
)

print("\n--- POPULATION DATA CLEANING ---")

print("Original population rows:", population_raw.height)
print("Clean population rows:", population_clean.height)
print("Rows removed:",
      population_raw.height - population_clean.height)


# ============================================================
# 3. CREATE DEPARTMENTS TABLE
# ============================================================

departments = population_clean.select(
    "state_code",
    "state_name"
).unique().sort("state_code")

con.register("departments_source", departments)

con.execute("""
    CREATE OR REPLACE TABLE departments AS
    SELECT * FROM departments_source
""")

con.unregister("departments_source")

print("\n--- DEPARTMENTS ---")
print("Departments:", departments.height)


# ============================================================
# 4. CREATE MUNICIPALITIES TABLE
# ============================================================

municipalities = population_clean.select(
    "municipality_code",
    "municipality_name",
    "state_code"
).unique().sort("municipality_code")

con.register("municipalities_source", municipalities)

con.execute("""
    CREATE OR REPLACE TABLE municipalities AS
    SELECT * FROM municipalities_source
""")

con.unregister("municipalities_source")

print("\n--- MUNICIPALITIES ---")
print("Municipalities:", municipalities.height)


# ============================================================
# 5. CREATE POPULATION TABLE
# ============================================================

population = population_clean.select(
    "municipality_code",
    "year",
    "geographic_area",
    "population"
)

con.register("population_source", population)

con.execute("""
    CREATE OR REPLACE TABLE population AS
    SELECT * FROM population_source
""")

con.unregister("population_source")

print("\n--- POPULATION ---")

print("Population records:", population.height)

print("Unique population records:",
      population.select(
          pl.struct(
              "municipality_code",
              "year",
              "geographic_area"
          ).n_unique()
      ).item())


# ============================================================
# 6. CREATE VALUE ADDED TABLE
# ============================================================

value_added_raw = pl.read_excel(
    DATA_DIR / "value_added.xlsx",
    sheet_name="Cuadro 1",
    read_options={"header_row": 10}
)

value_added_clean = value_added_raw.filter(
    pl.col("Código Municipio").str.contains(r"^\d{5}$")
).rename({
    "Código Municipio": "municipality_code",
    "Municipio ": "municipality_name",
    "Código Departamento": "state_code",
    "Departamento": "state_name",
    "2024p": "2024"
})

value_added = value_added_clean.unpivot(
    index=[
        "municipality_code",
        "municipality_name",
        "state_code",
        "state_name"
    ],
    variable_name="year",
    value_name="value_added_billion_cop"
).with_columns(
    pl.col("year").cast(pl.Int64)
).select(
    "municipality_code",
    "year",
    "value_added_billion_cop"
)

con.register("value_added_source", value_added)

con.execute("""
    CREATE OR REPLACE TABLE value_added AS
    SELECT * FROM value_added_source
""")

con.unregister("value_added_source")

print("\n--- VALUE ADDED ---")

print("Original value added rows:", value_added_raw.height)
print("Clean value added rows:", value_added_clean.height)

print("Rows removed:",
      value_added_raw.height - value_added_clean.height)

print("Value added records:", value_added.height)

print("Unique value added records:",
      value_added.select(
          pl.struct(
              "municipality_code",
              "year"
          ).n_unique()
      ).item())


# ============================================================
# 7. CREATE INDUSTRIES TABLE
# ============================================================

ciiu_raw = pl.read_excel(
    DATA_DIR / "ciiu.xlsx",
    sheet_name="CIIU 4 A.C. (2022)",
    read_options={"header_row": 1},
    schema_overrides={
        "División": pl.String,
        "Grupo": pl.String,
        "Clase": pl.String
    }
)

industry_records = []

section_code = None
section_name = None
division_code = None
division_name = None

for row in ciiu_raw.iter_rows(named=True):

    division = row["División"]
    group = row["Grupo"]
    description = row["Descripción"]

    # Identify CIIU sections
    if division is not None and division.startswith("SECCIÓN"):

        section_code = division.split()[-1]
        section_name = description

        division_code = None
        division_name = None

    # Identify CIIU divisions
    elif division is not None and division.isdigit():

        division_code = division
        division_name = description

    # Identify CIIU groups
    elif group is not None:

        industry_records.append({
            "ciiu_section": section_code,
            "section_name": section_name,
            "ciiu_division": division_code,
            "division_name": division_name,
            "ciiu_group": group,
            "group_name": description
        })

industries = pl.DataFrame(industry_records)

con.register("industries_source", industries)

con.execute("""
    CREATE OR REPLACE TABLE industries AS
    SELECT * FROM industries_source
""")

con.unregister("industries_source")

print("\n--- INDUSTRIES ---")

print("CIIU original records:", ciiu_raw.height)
print("Industry groups:", industries.height)

print("Unique industry groups:",
      industries["ciiu_group"].n_unique())

print("Industry null values:")
print(industries.null_count())

print(industries.head(5))


# ============================================================
# 8. CREATE BUSINESS STATISTICS TABLE
# ============================================================

cenu_path = DATA_DIR / "cenu_2024.parquet"
aggregated_path = DATA_DIR / "business_statistics.parquet"

data_source = os.environ.get("CENU_DATA_SOURCE", "api")

original_cenu_records = None

if data_source == "api":

    print("Data source: Official DANE API")

    business_statistics = fetch_business_statistics()

elif data_source == "original":

    print("Data source: Original CENU dataset")

    if not cenu_path.exists():
        raise FileNotFoundError(
            "Original CENU dataset not found."
        )

    cenu = pl.scan_parquet(cenu_path)

    business_statistics = cenu.group_by(
        "municipality_code",
        "ciiu_group"
    ).agg(
        pl.len().alias("economic_units")
    ).collect()

    original_cenu_records = cenu.select(
        pl.len()
    ).collect().item()

elif data_source == "aggregated":

    print("Data source: Aggregated CENU statistics")

    if not aggregated_path.exists():
        raise FileNotFoundError(
            "Aggregated CENU dataset not found."
        )

    business_statistics = pl.read_parquet(aggregated_path)

else:

    raise ValueError(
        "Invalid CENU_DATA_SOURCE. "
        "Choose api, original, or aggregated."
    )

# Validate business statistics before database construction

assert business_statistics.height > 0

assert business_statistics.select(
    "municipality_code",
    "ciiu_group"
).unique().height == business_statistics.height

# Create the business statistics table

con.register(
    "business_statistics_source",
    business_statistics
)

con.execute("""
    CREATE OR REPLACE TABLE business_statistics AS
    SELECT * FROM business_statistics_source
""")

con.unregister("business_statistics_source")

# Validate the stored database table

stored_records = con.execute("""
    SELECT COUNT(*)
    FROM business_statistics
""").fetchone()[0]

stored_economic_units = con.execute("""
    SELECT SUM(economic_units)
    FROM business_statistics
""").fetchone()[0]

expected_records = business_statistics.height

expected_economic_units = business_statistics[
    "economic_units"
].sum()

print("\n--- BUSINESS STATISTICS ---")

print("Data source:", data_source)

if original_cenu_records is not None:
    print("Original CENU records:", original_cenu_records)

print("DataFrame records:", expected_records)
print("Database records:", stored_records)

print("DataFrame economic units:", expected_economic_units)
print("Database economic units:", stored_economic_units)

print("Geographic areas:",
      business_statistics["municipality_code"].n_unique())

print("Industry groups:",
      business_statistics["ciiu_group"].n_unique())

print("Record difference:",
      expected_records - stored_records)

print("Economic unit difference:",
      expected_economic_units - stored_economic_units)

assert stored_records == expected_records

assert stored_economic_units == expected_economic_units

print("Business statistics successfully stored.")

# Preserve source data for independent Python verification

verification_source = business_statistics.with_columns(
    pl.lit(data_source).alias("data_source")
)

# ============================================================
# 9. VALIDATE INDUSTRY RELATIONSHIPS
# ============================================================

unmatched_industries = con.execute("""
    SELECT
        b.ciiu_group,
        SUM(b.economic_units) AS economic_units
    FROM business_statistics AS b
    LEFT JOIN industries AS i
        ON b.ciiu_group = i.ciiu_group
    WHERE i.ciiu_group IS NULL
    GROUP BY b.ciiu_group
    ORDER BY b.ciiu_group
""").fetchall()

print("\n--- INDUSTRY RELATIONSHIP VALIDATION ---")

print("Unmatched industry groups:")
print(unmatched_industries)

print("Records before join:",
      con.execute("""
          SELECT COUNT(*)
          FROM business_statistics
      """).fetchone()[0])

print("Records after join:",
      con.execute("""
          SELECT COUNT(*)
          FROM business_statistics AS b
          LEFT JOIN industries AS i
              ON b.ciiu_group = i.ciiu_group
      """).fetchone()[0])


# ============================================================
# 10. HANDLE UNMATCHED INDUSTRY CODES
# ============================================================

# Preserve economic units without inventing official
# industry classifications.

for group_code, economic_units in unmatched_industries:

    con.execute("""
        INSERT INTO industries
        VALUES (?, ?, ?, ?, ?, ?)
    """, [
        "UNKNOWN",
        "Unclassified",
        "UNKNOWN",
        "Unclassified",
        group_code,
        "Unmatched CIIU group " + group_code
    ])

print("\n--- UPDATED INDUSTRY CLASSIFICATION ---")

print("Updated industry groups:",
      con.execute("""
          SELECT COUNT(*)
          FROM industries
      """).fetchone()[0])

print("Remaining unmatched records:",
      con.execute("""
          SELECT COUNT(*)
          FROM business_statistics AS b
          LEFT JOIN industries AS i
              ON b.ciiu_group = i.ciiu_group
          WHERE i.ciiu_group IS NULL
      """).fetchone()[0])

print("Economic units after industry join:",
      con.execute("""
          SELECT SUM(b.economic_units)
          FROM business_statistics AS b
          INNER JOIN industries AS i
              ON b.ciiu_group = i.ciiu_group
      """).fetchone()[0])


# ============================================================
# 11. CREATE MUNICIPAL POVERTY TABLE
# ============================================================

poverty_raw = pl.read_excel(
    DATA_DIR / "municipal_poverty.xlsx",
    sheet_name="4_IPM Mpio dominios",
    schema_overrides={"ID": pl.String}
)

municipal_poverty = poverty_raw.rename({
    "ID": "municipality_code",
    "Municipio": "municipality_name",
    "IPM": "poverty_total",
    "Cabeceras": "poverty_urban",
    "IPM Centros poblados y rural disperso": "poverty_rural"
}).with_columns(
    pl.lit(2018).alias("year")
).select(
    "municipality_code",
    "year",
    "poverty_total",
    "poverty_urban",
    "poverty_rural"
)

con.register("municipal_poverty_source", municipal_poverty)

con.execute("""
    CREATE OR REPLACE TABLE municipal_poverty AS
    SELECT * FROM municipal_poverty_source
""")

con.unregister("municipal_poverty_source")

print("\n--- MUNICIPAL POVERTY ---")

print("Original poverty records:", poverty_raw.height)

print("Municipal poverty records:",
      municipal_poverty.height)

print("Unique geographic codes:",
      municipal_poverty["municipality_code"].n_unique())

print("Poverty null values:")
print(municipal_poverty.null_count())

# ============================================================
# 12. LOAD DEPARTMENTAL SOCIOECONOMIC DATA
# ============================================================

income_raw = pl.read_excel(
    DATA_DIR / "department_poverty.xlsx",
    sheet_name="Ingpc Act.Met.",
    read_options={"header_row": 10}
)

monetary_poverty_raw = pl.read_excel(
    DATA_DIR / "department_poverty.xlsx",
    sheet_name="Pobreza Monetaria Act.Met.",
    read_options={"header_row": 10}
)

gini_raw = pl.read_excel(
    DATA_DIR / "department_poverty.xlsx",
    sheet_name="Gini",
    read_options={"header_row": 10}
)

print("\n--- DEPARTMENTAL SOCIOECONOMIC DATA ---")

print("Income shape:", income_raw.shape)
print("Income columns:", income_raw.columns)
print(income_raw.head(5))

print("Monetary poverty shape:", monetary_poverty_raw.shape)
print("Monetary poverty columns:", monetary_poverty_raw.columns)
print(monetary_poverty_raw.head(5))

print("Gini shape:", gini_raw.shape)
print("Gini columns:", gini_raw.columns)
print(gini_raw.head(5))

# ============================================================
# 13. LOAD DEPARTMENTAL LABOR DATA
# ============================================================

labor_raw = pl.read_excel(
    DATA_DIR / "department_labor.xls",
    sheet_name="Departamentos anual",
    has_header=False
)

print("\n--- DEPARTMENTAL LABOR DATA ---")

print("Labor shape:", labor_raw.shape)
print(labor_raw.head(15))

# ============================================================
# 14. CLEAN DEPARTMENTAL SOCIOECONOMIC DATA
# ============================================================

# Normalize department names for matching
state_dictionary = departments.with_columns(
    pl.col("state_name")
    .str.to_uppercase()
    .str.replace_all(r"[.,]", "")
    .str.strip_chars()
    .alias("state_name_key")
)


# Function to clean socioeconomic indicators
def clean_state_indicator(data, indicator_name):

    cleaned = data.head(24).rename({
        "__UNNAMED__0": "state_name"
    }).with_columns(
        pl.col("state_name")
        .str.to_uppercase()
        .str.replace_all(r"[.,]", "")
        .str.strip_chars()
        .alias("state_name_key")
    ).join(
        state_dictionary.select(
            "state_name_key",
            "state_code"
        ),
        on="state_name_key",
        how="left"
    ).unpivot(
        index=["state_code"],
        on=["2021", "2022", "2023", "2024", "2025"],
        variable_name="year",
        value_name=indicator_name
    ).with_columns(
        pl.col("year").cast(pl.Int64)
    )

    return cleaned


# Clean each indicator
income_clean = clean_state_indicator(
    income_raw,
    "income_per_capita"
)

monetary_poverty_clean = clean_state_indicator(
    monetary_poverty_raw,
    "monetary_poverty"
)

gini_clean = clean_state_indicator(
    gini_raw,
    "gini"
)

# Combine socioeconomic indicators
socioeconomic_clean = income_clean.join(
    monetary_poverty_clean,
    on=["state_code", "year"],
    how="inner"
).join(
    gini_clean,
    on=["state_code", "year"],
    how="inner"
)

print("\n--- CLEAN SOCIOECONOMIC DATA ---")

print("Income records:", income_clean.height)
print("Monetary poverty records:", monetary_poverty_clean.height)
print("Gini records:", gini_clean.height)
print("Combined socioeconomic records:", socioeconomic_clean.height)

print("Socioeconomic null values:")
print(socioeconomic_clean.null_count())

# ============================================================
# 15. CLEAN DEPARTMENTAL LABOR DATA
# ============================================================

labor_records = []

current_state = None

labor_indicators = {
    "Tasa Global de Participación (TGP)": "participation_rate",
    "Tasa de Ocupación (TO)": "employment_rate",
    "Tasa de Desocupación (TD)": "unemployment_rate"
}

state_names = departments["state_name"].to_list()

for row in labor_raw.iter_rows():

    label = row[0]

    # Identify the department
    if label in state_names:

        current_state = label

    # Extract the selected labor indicators
    elif label in labor_indicators and current_state is not None:

        for year in range(2007, 2026):

            labor_records.append({
                "state_name": current_state,
                "year": year,
                "indicator": labor_indicators[label],
                "value": row[year - 2006]
            })

labor_long = pl.DataFrame(labor_records)

# Match department codes and pivot indicators
labor_clean = labor_long.join(
    departments,
    on="state_name",
    how="left"
).pivot(
    on="indicator",
    index=["state_code", "year"],
    values="value"
)

print("\n--- CLEAN LABOR DATA ---")

print("Labor long records:", labor_long.height)
print("Labor clean records:", labor_clean.height)

print("Departments covered:",
      labor_clean["state_code"].n_unique())

print("Labor null values:")
print(labor_clean.null_count())

# ============================================================
# 16. CREATE DEPARTMENT INDICATORS TABLE
# ============================================================

department_indicators = socioeconomic_clean.join(
    labor_clean,
    on=["state_code", "year"],
    how="left"
).sort(
    "state_code",
    "year"
)

con.register(
    "department_indicators_source",
    department_indicators
)

con.execute("""
    CREATE OR REPLACE TABLE department_indicators AS
    SELECT * FROM department_indicators_source
""")

con.unregister("department_indicators_source")

print("\n--- DEPARTMENT INDICATORS ---")

print("Records before join:", socioeconomic_clean.height)
print("Records after join:", department_indicators.height)

print("Department indicator records:",
      department_indicators.height)

print("Departments covered:",
      department_indicators["state_code"].n_unique())

print("Unique department-year combinations:",
      department_indicators.select(
          pl.struct("state_code", "year").n_unique()
      ).item())

print("Department indicator null values:")
print(department_indicators.null_count())

print(department_indicators.head(5))

# ============================================================
# 17. ADD ENGLISH INDUSTRY TRANSLATIONS
# ============================================================

industry_translations = pl.read_csv(
    DATA_DIR / "industry_translations_en.csv",
    schema_overrides={
        "ciiu_section": pl.String,
        "ciiu_division": pl.String,
        "ciiu_group": pl.String
    }
)

industry_translations = industry_translations.select(
    "ciiu_group",
    "section_name_en",
    "division_name_en",
    "group_name_en"
)

# Retrieve the existing industry table

industries_original = con.execute("""
    SELECT * FROM industries
""").pl()

# Join the original descriptions with English translations

industries_translated = industries_original.join(
    industry_translations,
    on="ciiu_group",
    how="left"
)

# Provide descriptions for unclassified industry codes

industries_translated = industries_translated.with_columns(

    pl.when(pl.col("ciiu_section") == "UNKNOWN")
    .then(pl.lit("Unclassified"))
    .otherwise(pl.col("section_name_en"))
    .alias("section_name_en"),

    pl.when(pl.col("ciiu_section") == "UNKNOWN")
    .then(pl.lit("Unclassified"))
    .otherwise(pl.col("division_name_en"))
    .alias("division_name_en"),

    pl.when(pl.col("ciiu_section") == "UNKNOWN")
    .then(
        pl.concat_str([
            pl.lit("Unmatched CIIU group "),
            pl.col("ciiu_group")
        ])
    )
    .otherwise(pl.col("group_name_en"))
    .alias("group_name_en")
)

print("\n--- ENGLISH INDUSTRY TRANSLATIONS ---")

print("Records before join:", industries_original.height)
print("Records after join:", industries_translated.height)

print("Missing translations:")
print(industries_translated.null_count())

# Validate the translations

assert industries_translated.height == industries_original.height

assert (
    industries_translated["ciiu_group"].n_unique()
    == industries_original.height
)

for column in [
    "section_name_en",
    "division_name_en",
    "group_name_en"
]:
    assert industries_translated[column].null_count() == 0

# Update the database table

con.register(
    "industries_translated_source",
    industries_translated
)

con.execute("""
    CREATE OR REPLACE TABLE industries AS
    SELECT * FROM industries_translated_source
""")

con.unregister("industries_translated_source")

print("Industry translations successfully integrated.")

# ============================================================
# 18. VALIDATE DATABASE RELATIONSHIPS
# ============================================================

print("\n--- DATABASE RELATIONSHIP VALIDATION ---")

relationships = [
    ("municipalities", "departments", "state_code"),
    ("population", "municipalities", "municipality_code"),
    ("value_added", "municipalities", "municipality_code"),
    ("business_statistics", "municipalities", "municipality_code"),
    ("business_statistics", "industries", "ciiu_group"),
    ("municipal_poverty", "municipalities", "municipality_code"),
    ("department_indicators", "departments", "state_code")
]

for source_table, reference_table, key in relationships:

    records_before = con.execute(f"""
        SELECT COUNT(*)
        FROM {source_table}
    """).fetchone()[0]

    records_after = con.execute(f"""
        SELECT COUNT(*)
        FROM {source_table} AS s
        LEFT JOIN {reference_table} AS r
            ON s.{key} = r.{key}
    """).fetchone()[0]

    unmatched_records = con.execute(f"""
        SELECT COUNT(*)
        FROM {source_table} AS s
        LEFT JOIN {reference_table} AS r
            ON s.{key} = r.{key}
        WHERE r.{key} IS NULL
    """).fetchone()[0]

    print(f"\n{source_table} -> {reference_table}")
    print("Records before join:", records_before)
    print("Records after join:", records_after)
    print("Unmatched records:", unmatched_records)

    assert records_before == records_after
    assert unmatched_records == 0   


# Identify missing departmental labor indicators
print("\nDepartments with missing labor indicators:")

print(con.execute("""
    SELECT
        d.state_name,
        COUNT(*) AS missing_years
    FROM department_indicators AS i
    JOIN departments AS d
        ON i.state_code = d.state_code
    WHERE i.unemployment_rate IS NULL
    GROUP BY d.state_name
""").fetchall())

# Save the verification source after successful validation

verification_source_path = DATA_DIR / "verification_source.parquet"

verification_source.write_parquet(
    verification_source_path,
    compression="zstd"
)

print("\n--- VERIFICATION SOURCE ---")

print("Data source:", data_source)

print("Verification records:", verification_source.height)

print(
    "Verification economic units:",
    verification_source["economic_units"].sum()
)

print("Verification file:", verification_source_path)

# ============================================================
# 19. DATABASE SUMMARY
# ============================================================

print("\n--- DATABASE SUMMARY ---")

tables = con.execute("SHOW TABLES").fetchall()

for table in tables:

    table_name = table[0]

    record_count = con.execute(
        f'SELECT COUNT(*) FROM "{table_name}"'
    ).fetchone()[0]

    print(f"{table_name}: {record_count:,} records")

print("\nTotal database tables:", len(tables))

print("Database location:", DB_PATH)


# ============================================================
# 20. CLOSE DATABASE CONNECTION
# ============================================================

con.close()

print("\nDatabase build completed.")
