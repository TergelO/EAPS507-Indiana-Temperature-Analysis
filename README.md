# Temperature Changes in Indiana (1980–2025)

## Project Overview
This project investigates how Indiana's average annual temperature changed between 1980 and 2025.
The analysis uses Python and xarray to examine historical temperature patterns, calculate anomalies, and compare seasonal temperatures.

## Research Question
How has Indiana's average annual temperature changed from 1980 to 2025?

## Data Source
National Oceanic and Atmospheric Administration (NOAA)
Dataset: Climate at a Glance – Statewide Time Series

Website: https://www.ncei.noaa.gov/access/monitoring/climate-at-a-glance/statewide/time-series/12/tavg/1/0/1980-2025

Data:
- State: Indiana
- Parameter: Average Temperature
- Time Scale: Monthly
- Period: 1980–2025
- Units: Degrees Fahrenheit (°F)

## Methods
1. Load and inspect NOAA temperature data.
2. Clean and organize the data using pandas and xarray.
3. Calculate annual average temperatures.
4. Calculate annual temperature anomalies.
5. Compare seasonal temperatures between 1980–1989 and 2016–2025.
6. Create scientific figures.
7. Test reusable Python functions.

## Results
The calculated linear temperature trend was +0.49 °F per decade.
The largest seasonal temperature difference between the two comparison periods was in winter (+4.27 °F).

## Project Structure
- notebooks/: Jupyter analysis notebook
- src/: Reusable Python functions
- tests/: Automated function tests
- figures/: Scientific graphs
- data/: NOAA temperature dataset

## How to Run
1. Install the packages listed in requirements.txt.
2. Open notebooks/Indiana_Temperature_Analysis.ipynb.
3. Run the notebook cells from beginning to end.
4. Run the tests using:
   python -m pytest tests/ -v

## Limitations
This project uses statewide average temperatures, which may not capture local temperature differences. Annual averages can also hide short-term weather extremes.
