# Colombia Atlas AI

*Explore Markets. Discover Opportunities.*

An AI-powered market intelligence platform that helps entrepreneurs identify, evaluate, and compare business opportunities in Colombia using official economic and business data.

**Author:** Antonio José Llano Aguilar  
**Course:** OIM6301 – Programming for Business Analytics  
**Institution:** Babson College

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

*Pending development and deployment.*

**Application link:** Pending

**Walkthrough video:** Pending

Planned local commands:

- `uv sync`
- `uv run python db/build.py`
- `uv run marimo run colombia_atlas_ai.py`

## The Person Who Tried It

*Pending user testing.*

A business owner from Cali in the air conditioning industry will test the application to explore potential markets for expansion. His questions, feedback, and resulting improvements will be documented here.

## How I Know These Numbers Are Right

*Pending implementation.*

I will independently calculate the number of economic units in a selected municipality and CIIU group using Python and compare the result with the SQL query.

Both results should agree. A runnable verification cell will be included in the notebook.

## Your SQL Join and Your AI Step

*Pending implementation.*

The SQL joins will combine business, geographic, and economic information. The AI step will interpret these results and generate personalized market insights.

**SQL cell:** Pending

**AI cell:** Pending

## The Verification Question

*Pending development.*

I will document an example of AI-generated code or output that I independently reviewed, verified, or corrected, including a reference to the relevant commit or notebook cell.

## Going Further

After completing the core functionality, I plan to explore:

- **Interactive AI Assistant:** Follow-up questions about market analysis.
- **AI Industry Finder:** CIIU classification suggestions based on business descriptions.
- **Interactive Map:** Geographic visualization of economic activities and MAI scores.

The attempted improvements and their results will be documented here.