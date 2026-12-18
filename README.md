
# Python Web Scraping Project

A Python web scraping application developed with Requests and BeautifulSoup to extract book information from Books to Scrape.

## Project Overview

This project automatically extracts information from 50 pages of an online bookstore, collecting approximately 1,000 book records.

The extracted data is exported to CSV and stored in a SQLite database.

The project also includes automated tests using Pytest.

## Technologies

- Python 3.13
- Requests
- BeautifulSoup4
- Pandas
- SQLite
- Pytest
- Pytest-HTML
- Git and GitHub

## Features

- Automated web scraping.
- Pagination handling.
- Extraction of 1,000 books.
- Book title and price extraction.
- Availability and rating extraction.
- CSV data export.
- SQLite database storage.
- Automated testing with Pytest.
- HTML test report generation.

## Project Structure

```text
webscraping-python/
│
├── scraper/
│   ├── __init__.py
│   ├── scraper.py
│   └── database.py
│
├── tests/
│   ├── __init__.py
│   └── test_scraper.py
│
├── data/
│   └── productos.csv
│
├── reports/
│   └── reporte.html
│
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
```

Navigate to the project folder:

```bash
cd webscraping-python
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the environment on Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the project

```bash
python main.py
```

The extracted data will be saved in:

- data/productos.csv
- data/productos.db

## Run automated tests

```bash
pytest -v
```

Generate an HTML test report:

```bash
pytest -v --html=reports/reporte.html --self-contained-html
```

## Test Results

Initial test execution:

- Total tests: 5
- Passed: 5
- Failed: 0

## Data Source

Books to Scrape:

https://books.toscrape.com/

## Author

Python Web Scraping and QA Automation Portfolio Project.
