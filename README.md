# Project Time Keeper CLI

A simple command-line application to track time spent on different projects.

![Tests](https://github.com/username/repo/actions/workflows/tests.yml/badge.svg)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)

## Installation

1.  Clone this repository:
    ```bash
    git clone https://github.com/username/repo.git
    cd repo
    ```
2.  Create a virtual environment (recommended):
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    ```
3.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```

## Usage

You can run the application using `python -m src.main`.

### Start tracking a new project
```bash
python -m src.main start my-awesome-project
```

### Stop the current session
```bash
python -m src.main stop
```

### Check the status of the current session
```bash
python -m src.main status
```

### View all logged sessions
```bash
python -m src.main log
```

### Generate a report for a project
```bash
python -m src.main report my-awesome-project
```

## Features

- ✅ Start and stop time tracking for projects.
- ✅ See the status of the current session.
- ✅ Log all sessions for all projects.
- ✅ Generate a summary report for a specific project.
- ✅ Data is stored in a JSON file in your home directory (`~/.time_tracker/data.json`).

## Testing

Run the test suite with pytest:
```bash
python -m pytest
```

For verbose output:
```bash
python -m pytest -v
```

## AI-Assisted Development

This project was developed with assistance from AI tools including Gemini. For details on how AI was used, see [AGENTS.md](AGENTS.md).

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
