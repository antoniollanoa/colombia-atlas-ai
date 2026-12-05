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


if __name__ == "__main__":
    app.run()
