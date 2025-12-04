import pytest
from src.main import run_time_tracker

def test_run_time_tracker():
    """
    Test that run_time_tracker returns the expected string.
    """
    assert run_time_tracker() == "Time Tracker CLI is running!"
