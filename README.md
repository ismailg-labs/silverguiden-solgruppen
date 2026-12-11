# Silverguiden

A Flask-based web application for converting and valuing historical Swedish silver coins.

## Features

- Coin conversion based on the monetary systems of 1525 and 1790.
- Conversion of mixed coin denominations.
- Silver weight calculation.
- Calculation of metal value, age premium and collector value.
- Automatic silver price retrieval from Liberty Silver.
- Five-minute price caching with timestamps and error handling.

## Technologies

- Python
- Flask
- HTML / Jinja2
- Requests
- Pytest

## Installation

```bash
pip install flask requests pytest
```

## Run the application

```bash
python app.py
```

Open http://127.0.0.1:5000 in your browser.

## Run tests

```bash
pytest -q
```

The project contains 36 automated tests covering functionality from all five sprints.

## Project

Developed by Solgruppen – DEVOPS26, Nackademin.