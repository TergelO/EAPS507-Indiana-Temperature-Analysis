# NOAA Indiana Temperature Dataset
## Data Source
The dataset was downloaded from the National Oceanic and Atmospheric Administration (NOAA), Climate at a Glance.
Website: https://www.ncei.noaa.gov/access/monitoring/climate-at-a-glance/statewide/time-series

## Dataset Information
- Region: Indiana, United States
- Time Period: January 1980 – December 2025
- Variable: Average monthly temperature
- Units: Degrees Fahrenheit (°F)
- Number of Observations: 552
- File Format: CSV

## How to Download the Data
1. Visit the NOAA Climate at a Glance website.
2. Select Indiana as the state.
3. Select Average Temperature as the parameter.
4. Choose 1-Month as the time scale.
5. Select All Months.
6. Set the start year to 1980 and the end year to 2025.
7. Download the data as a CSV file.
8. Save the file as `data.csv` inside the `data` folder.

## Data Usage
I used this dataset to calculate annual average temperatures, temperature anomalies, and seasonal temperature differences using Python and xarray.