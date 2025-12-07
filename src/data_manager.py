import json
from pathlib import Path

def get_data_file_path() -> Path:
    """Returns the path to the data file."""
    return Path.home() / ".time_tracker" / "data.json"

def initialize_data_file(data_file: Path = None) -> None:
    """
    Initializes the data file if it doesn't exist.
    """
    if data_file is None:
        data_file = get_data_file_path()
    if not data_file.parent.exists():
        data_file.parent.mkdir(parents=True)
    if not data_file.exists():
        with open(data_file, "w") as f:
            json.dump({"projects": {}, "active_session": None}, f, indent=4)

def read_data(data_file: Path = None) -> dict:
    """
    Reads the data from the data file.
    """
    if data_file is None:
        data_file = get_data_file_path()
    if not data_file.exists():
        initialize_data_file(data_file)
    with open(data_file, "r") as f:
        return json.load(f)

def write_data(data: dict, data_file: Path = None) -> None:
    """
    Writes data to the data file.
    """
    if data_file is None:
        data_file = get_data_file_path()
    with open(data_file, "w") as f:
        json.dump(data, f, indent=4)
