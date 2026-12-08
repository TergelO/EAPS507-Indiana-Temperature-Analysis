import sys
from pathlib import Path
import numpy as np
import pandas as pd
import pytest
import xarray as xr

sys.path.insert(
    0, str(Path(__file__).resolve().parents[1] / "src"))

from analysis_tools import (
    calculate_annual_average,
    calculate_anomalies,
    calculate_seasonal_average)
def test_annual_average():
    # Normal calculation
    dates = pd.date_range("2020-01-01", periods=12, freq="MS")
    temperatures = xr.DataArray(
        np.arange(1, 13, dtype=float),
        coords={"time": dates},
        dims=["time"])
    result = calculate_annual_average(temperatures)
    assert np.isclose(result.item(), 6.5)
def test_invalid_input():
    # Invalid input should raise an error
    with pytest.raises(TypeError):
        calculate_annual_average([10, 20, 30])
def test_vectorized_anomalies():
    # Test calculation with multiple values
    temperatures = xr.DataArray(
        [10.0, 20.0, 30.0],
        dims=["time"])
    result = calculate_anomalies(temperatures)
    np.testing.assert_allclose(
        result.values, [-10.0, 0.0, 10.0])
def test_seasonal_average():
    # Test selected winter months
    dates = pd.date_range("2020-01-01", periods=12, freq="MS")
    temperatures = xr.DataArray(
        np.arange(1, 13, dtype=float),
        coords={"time": dates},
        dims=["time"])
    result = calculate_seasonal_average(
        temperatures, [12, 1, 2])
    assert np.isclose(result.item(), 5.0)