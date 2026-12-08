
import numpy as np
import xarray as xr

def calculate_annual_average(temperature):
    """Calculate annual average temperatures."""
    if not isinstance(temperature, xr.DataArray):
        raise TypeError("Input must be an xarray DataArray")
    if "time" not in temperature.dims:
        raise ValueError("Input must have a time dimension")
    return temperature.resample(time="YS").mean()

def calculate_anomalies(annual_temperature):
    """Calculate temperature anomalies."""
    if not isinstance(annual_temperature, xr.DataArray):
        raise TypeError("Input must be an xarray DataArray")
    return annual_temperature - annual_temperature.mean()

def calculate_seasonal_average(temperature, months):
    """Calculate average temperature for selected months."""
    if not isinstance(temperature, xr.DataArray):
        raise TypeError("Input must be an xarray DataArray")
    if "time" not in temperature.dims:
        raise ValueError("Input must have a time dimension")

    months = np.asarray(months)
    if months.size == 0 or np.any((months < 1) | (months > 12)):
        raise ValueError("Months must be between 1 and 12")

    selected = temperature.where(
        temperature.time.dt.month.isin(months),
        drop=True
    )
    return selected.mean(dim="time")
