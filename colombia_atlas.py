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


if __name__ == "__main__":
    app.run()
