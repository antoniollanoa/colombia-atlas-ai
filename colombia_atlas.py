import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo

    return (mo,)


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    # Colombia Atlas AI
    ### Explore Markets. Discover Opportunities.

    An AI-powered market intelligence tool designed to help
    entrepreneurs and businesses explore economic opportunities
    across Colombia using official DANE data.
    """)
    return


@app.cell
def _():
    import duckdb
    import polars as pl
    import altair as alt
    from pathlib import Path

    return Path, duckdb


@app.cell
def _(Path, duckdb):
    db_path = Path("db/database.duckdb")

    con = duckdb.connect(str(db_path), read_only=True)
    return (con,)


@app.cell(hide_code=True)
def _(con, mo):
    _df = mo.sql(
        f"""
        SHOW TABLES;
        """,
        engine=con
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 1. Geographic Data

    Retrieve Colombian departments and municipalities to support
    geographic selection and market analysis.
    """)
    return


@app.cell(hide_code=True)
def _(con, departments, mo):
    departments_df = mo.sql(
        f"""
        SELECT
            state_code,
            state_name
        FROM departments
        ORDER BY state_name;
        """,
        engine=con
    )
    return (departments_df,)


@app.cell(hide_code=True)
def _(con, departments, mo, municipalities):
    municipalities_df = mo.sql(
        f"""
        SELECT
            m.municipality_code,
            m.municipality_name,
            m.state_code,
            d.state_name
        FROM municipalities AS m
        INNER JOIN departments AS d
            ON m.state_code = d.state_code
        ORDER BY
            d.state_name,
            m.municipality_name;
        """,
        engine=con
    )
    return (municipalities_df,)


@app.cell
def _(departments_df, municipalities_df):
    print("Departments:", departments_df.shape[0])
    print("Municipalities:", municipalities_df.shape[0])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 2. Industry Classification

    Retrieve the CIIU industry hierarchy to support industry
    selection and economic activity analysis.
    """)
    return


@app.cell(hide_code=True)
def _(con, industries, mo):
    industry_sections_df = mo.sql(
        f"""
        SELECT DISTINCT
            ciiu_section,
            section_name_en
        FROM industries
        WHERE ciiu_section != 'UNKNOWN'
        ORDER BY ciiu_section;
        """,
        engine=con
    )
    return (industry_sections_df,)


@app.cell(hide_code=True)
def _(con, industries, mo):
    industry_divisions_df = mo.sql(
        f"""
        SELECT DISTINCT
            ciiu_section,
            ciiu_division,
            division_name_en
        FROM industries
        WHERE ciiu_section != 'UNKNOWN'
        ORDER BY ciiu_division;
        """,
        engine=con
    )
    return (industry_divisions_df,)


@app.cell(hide_code=True)
def _(con, industries, mo):
    industry_groups_df = mo.sql(
        f"""
        SELECT
            ciiu_section,
            ciiu_division,
            ciiu_group,
            group_name_en
        FROM industries
        WHERE ciiu_section != 'UNKNOWN'
        ORDER BY ciiu_group;
        """,
        engine=con
    )
    return (industry_groups_df,)


@app.cell
def _(industry_divisions_df, industry_groups_df, industry_sections_df):
    print("Industry sections:", industry_sections_df.shape[0])
    print("Industry divisions:", industry_divisions_df.shape[0])
    print("Industry groups:", industry_groups_df.shape[0])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 3. Demographic Indicators

    Analyze municipality population, projected population growth,
    and urbanization to understand potential market size.
    """)
    return


@app.cell(hide_code=True)
def _(con, mo, population):
    municipality_population_df = mo.sql(
        f"""
        SELECT
            municipality_code,
            year,
            population
        FROM population
        WHERE geographic_area = 'Total'
        ORDER BY municipality_code, year;
        """,
        engine=con
    )
    return (municipality_population_df,)


@app.cell(hide_code=True)
def _(con, mo, population):
    population_growth_df = mo.sql(
        f"""
        SELECT
            p1.municipality_code,
            p1.population AS population_2024,
            p2.population AS population_2030,
            ROUND(
                (p2.population - p1.population) * 100.0
                / NULLIF(p1.population, 0),
                2
            ) AS population_growth_pct
        FROM population AS p1
        INNER JOIN population AS p2
            ON p1.municipality_code = p2.municipality_code
        WHERE p1.year = 2024
            AND p2.year = 2030
            AND p1.geographic_area = 'Total'
            AND p2.geographic_area = 'Total'
        ORDER BY population_growth_pct DESC;
        """,
        engine=con
    )
    return (population_growth_df,)


@app.cell(hide_code=True)
def _(con, mo, population):
    urbanization_df = mo.sql(
        f"""
        SELECT
            p1.municipality_code,
            p1.population AS urban_population,
            p2.population AS total_population,
            ROUND(
                p1.population * 100.0
                / NULLIF(p2.population, 0),
                2
            ) AS urbanization_pct
        FROM population AS p1
        INNER JOIN population AS p2
            ON p1.municipality_code = p2.municipality_code
            AND p1.year = p2.year
        WHERE p1.year = 2024
            AND p1.geographic_area = 'Cabecera Municipal'
            AND p2.geographic_area = 'Total'
        ORDER BY urbanization_pct DESC;
        """,
        engine=con
    )
    return (urbanization_df,)


@app.cell
def _(municipality_population_df, population_growth_df, urbanization_df):
    print("Population records:", municipality_population_df.shape[0])
    print("Population growth records:", population_growth_df.shape[0])
    print("Urbanization records:", urbanization_df.shape[0])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 4. Economic Indicators

    Analyze municipal economic output, value added per capita,
    and historical economic performance.
    """)
    return


@app.cell(hide_code=True)
def _(con, mo, value_added):
    value_added_df = mo.sql(
        f"""
        SELECT
            municipality_code,
            year,
            value_added_billion_cop
        FROM value_added
        ORDER BY municipality_code, year;
        """,
        engine=con
    )
    return (value_added_df,)


@app.cell(hide_code=True)
def _(con, mo, population, value_added):
    value_added_per_capita_df = mo.sql(
        f"""
        SELECT
            v.municipality_code,
            v.year,
            v.value_added_billion_cop,
            p.population,
            ROUND(
                v.value_added_billion_cop * 1000000000.0
                / NULLIF(p.population, 0),
                2
            ) AS value_added_per_capita_cop
        FROM value_added AS v
        INNER JOIN population AS p
            ON v.municipality_code = p.municipality_code
            AND v.year = p.year
        WHERE v.year = 2024
            AND p.geographic_area = 'Total'
        ORDER BY value_added_per_capita_cop DESC;
        """,
        engine=con
    )
    return (value_added_per_capita_df,)


@app.cell(hide_code=True)
def _(con, mo, value_added):
    economic_growth_df = mo.sql(
        f"""
        SELECT
            v1.municipality_code,
            v1.value_added_billion_cop AS value_added_2019,
            v2.value_added_billion_cop AS value_added_2024,
            ROUND(
                (v2.value_added_billion_cop
                - v1.value_added_billion_cop) * 100.0
                / NULLIF(v1.value_added_billion_cop, 0),
                2
            ) AS nominal_economic_growth_pct
        FROM value_added AS v1
        INNER JOIN value_added AS v2
            ON v1.municipality_code = v2.municipality_code
        WHERE v1.year = 2019
            AND v2.year = 2024
        ORDER BY nominal_economic_growth_pct DESC;
        """,
        engine=con
    )
    return (economic_growth_df,)


@app.cell
def _(economic_growth_df, value_added_df, value_added_per_capita_df):
    print("Historical value added records:", value_added_df.shape[0])
    print("Value added per capita records:", value_added_per_capita_df.shape[0])
    print("Economic growth records:", economic_growth_df.shape[0])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 5. Business Statistics

    Analyze the distribution, concentration, and density of
    economic units across Colombian municipalities and industries.
    """)
    return


@app.cell(hide_code=True)
def _(business_statistics, con, mo):
    municipality_business_df = mo.sql(
        f"""
        SELECT
            municipality_code,
            SUM(economic_units) AS total_economic_units
        FROM business_statistics
        GROUP BY municipality_code
        ORDER BY total_economic_units DESC;
        """,
        engine=con
    )
    return (municipality_business_df,)


@app.cell(hide_code=True)
def _(business_statistics, con, industries, mo):
    national_industry_df = mo.sql(
        f"""
        SELECT
            b.ciiu_group,
            i.group_name_en,
            SUM(b.economic_units) AS national_economic_units
        FROM business_statistics AS b
        INNER JOIN industries AS i
            ON b.ciiu_group = i.ciiu_group
        GROUP BY
            b.ciiu_group,
            i.group_name_en
        ORDER BY national_economic_units DESC;
        """,
        engine=con
    )
    return (national_industry_df,)


@app.cell(hide_code=True)
def _(business_statistics, con, industries, mo):
    municipality_industry_df = mo.sql(
        f"""
        SELECT
            b.municipality_code,
            b.ciiu_group,
            i.group_name_en,
            b.economic_units
        FROM business_statistics AS b
        INNER JOIN industries AS i
            ON b.ciiu_group = i.ciiu_group
        ORDER BY
            b.municipality_code,
            b.economic_units DESC;
        """,
        engine=con
    )
    return (municipality_industry_df,)


@app.cell(hide_code=True)
def _(business_statistics, con, mo, population):
    industry_density_df = mo.sql(
        f"""
        SELECT
            b.municipality_code,
            b.ciiu_group,
            b.economic_units,
            p.population,
            ROUND(
                b.economic_units * 10000.0
                / NULLIF(p.population, 0),
                2
            ) AS industry_density
        FROM business_statistics AS b
        INNER JOIN population AS p
            ON b.municipality_code = p.municipality_code
        WHERE p.year = 2024
            AND p.geographic_area = 'Total'
        ORDER BY industry_density DESC;
        """,
        engine=con
    )
    return (industry_density_df,)


@app.cell
def _(
    industry_density_df,
    municipality_business_df,
    municipality_industry_df,
    national_industry_df,
):
    print("Municipality business records:", municipality_business_df.shape[0])
    print("National industry records:", national_industry_df.shape[0])
    print("Municipality industry records:", municipality_industry_df.shape[0])
    print("Industry density records:", industry_density_df.shape[0])

    print("Total municipal economic units:",
          municipality_business_df["total_economic_units"].sum())

    print("Total national economic units:",
          national_industry_df["national_economic_units"].sum())
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 6. Location Quotient

    Measure the relative specialization of municipalities
    in specific industries compared with the national economy.
    """)
    return


@app.cell(hide_code=True)
def _(business_statistics, con, mo):
    location_quotient_df = mo.sql(
        f"""
        WITH municipal_totals AS (
            SELECT
                municipality_code,
                SUM(economic_units) AS municipal_total
            FROM business_statistics
            GROUP BY municipality_code
        ),

        industry_totals AS (
            SELECT
                ciiu_group,
                SUM(economic_units) AS industry_total
            FROM business_statistics
            GROUP BY ciiu_group
        ),

        national_total AS (
            SELECT
                SUM(economic_units) AS national_total
            FROM business_statistics
        )

        SELECT
            b.municipality_code,
            b.ciiu_group,
            b.economic_units,
            m.municipal_total,
            i.industry_total,
            n.national_total,
            ROUND(
                (b.economic_units * 1.0 / m.municipal_total)
                /
                (i.industry_total * 1.0 / n.national_total),
                4
            ) AS location_quotient
        FROM business_statistics AS b
        INNER JOIN municipal_totals AS m
            ON b.municipality_code = m.municipality_code
        INNER JOIN industry_totals AS i
            ON b.ciiu_group = i.ciiu_group
        CROSS JOIN national_total AS n
        ORDER BY location_quotient DESC;
        """,
        engine=con
    )
    return (location_quotient_df,)


@app.cell
def _(location_quotient_df):
    print("Location quotient records:", location_quotient_df.shape[0])

    print("Missing LQ values:",
          location_quotient_df["location_quotient"].null_count())

    print("Minimum LQ:",
          location_quotient_df["location_quotient"].min())

    print("Maximum LQ:",
          location_quotient_df["location_quotient"].max())

    print("Total economic units:",
          location_quotient_df["economic_units"].sum())
    return


@app.cell(hide_code=True)
def _(con, departments, industries, location_quotient_df, mo, municipalities):
    extreme_lq_df = mo.sql(
        f"""
        SELECT
            m.municipality_name,
            d.state_name,
            l.ciiu_group,
            i.group_name_en,
            l.economic_units,
            l.municipal_total,
            l.industry_total,
            l.location_quotient
        FROM location_quotient_df AS l
        INNER JOIN municipalities AS m
            ON l.municipality_code = m.municipality_code
        INNER JOIN departments AS d
            ON m.state_code = d.state_code
        INNER JOIN industries AS i
            ON l.ciiu_group = i.ciiu_group
        ORDER BY l.location_quotient DESC
        LIMIT 10;
        """,
        engine=con
    )
    return


@app.cell(hide_code=True)
def _(con, location_quotient_df, mo):
    lq_distribution_df = mo.sql(
        f"""
        SELECT
            MIN(location_quotient) AS minimum,
            AVG(location_quotient) AS average,
            MEDIAN(location_quotient) AS median,
            QUANTILE_CONT(location_quotient, 0.90) AS percentile_90,
            QUANTILE_CONT(location_quotient, 0.95) AS percentile_95,
            QUANTILE_CONT(location_quotient, 0.99) AS percentile_99,
            MAX(location_quotient) AS maximum
        FROM location_quotient_df;
        """,
        engine=con
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 7. Socioeconomic Indicators

    Analyze poverty, income, inequality, and labor market
    conditions to understand the socioeconomic environment
    of potential markets.
    """)
    return


@app.cell
def _(con, mo, municipal_poverty):
    municipal_poverty_df = mo.sql(
        f"""
        SELECT
            municipality_code,
            year,
            poverty_total,
            poverty_urban,
            poverty_rural
        FROM municipal_poverty
        WHERE year = 2018
        ORDER BY poverty_total;
        """,
        engine=con
    )
    return (municipal_poverty_df,)


@app.cell
def _(con, department_indicators, departments, mo):
    department_socioeconomic_df = mo.sql(
        f"""
        SELECT
            s.state_code,
            d.state_name,
            s.year,
            s.income_per_capita,
            s.monetary_poverty,
            s.gini,
            s.participation_rate,
            s.employment_rate,
            s.unemployment_rate
        FROM department_indicators AS s
        INNER JOIN departments AS d
            ON s.state_code = d.state_code
        ORDER BY d.state_name, s.year;
        """,
        engine=con
    )
    return (department_socioeconomic_df,)


@app.cell(hide_code=True)
def _(con, department_socioeconomic_df, mo):
    latest_socioeconomic_df = mo.sql(
        f"""
        SELECT
            *
        FROM department_socioeconomic_df
        WHERE year = 2025
        ORDER BY state_name;
        """,
        engine=con
    )
    return (latest_socioeconomic_df,)


@app.cell
def _(
    department_socioeconomic_df,
    latest_socioeconomic_df,
    municipal_poverty_df,
):
    print("Municipal poverty records:",
          municipal_poverty_df.shape[0])

    print("Departmental socioeconomic records:",
          department_socioeconomic_df.shape[0])

    print("Latest socioeconomic records:",
          latest_socioeconomic_df.shape[0])

    print("Missing municipal poverty values:",
          municipal_poverty_df["poverty_total"].null_count())

    print("Missing unemployment values:",
          latest_socioeconomic_df["unemployment_rate"].null_count())
    return


if __name__ == "__main__":
    app.run()
