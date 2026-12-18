# 📚 Python Web Scraping & QA Automation Project

A Python web scraping project that extracts book information from [Books to Scrape](https://books.toscrape.com/), stores the collected data in CSV and SQLite, and includes automated tests using Pytest.

This project demonstrates practical skills in web scraping, data extraction, database management, test automation, and quality assurance.

## 🚀 Project Overview

The application navigates through the website's 50 pages and extracts information about 1,000 books.

For each book, it collects:

- **Title:** Book name.
- **Price:** Listed price.
- **Availability:** Stock availability.
- **Rating:** Book rating.

The extracted information is exported to a CSV file and stored in a SQLite database.

## 🛠️ Technologies

- **Python 3** – Main programming language.
- **Requests** – HTTP requests.
- **BeautifulSoup4** – HTML parsing and data extraction.
- **Pandas** – Data processing and CSV export.
- **SQLite** – Data storage.
- **Pytest** – Automated testing.
- **Pytest-HTML** – HTML test reports.
- **Git & GitHub** – Version control.

## ✨ Features

- Extracts data from multiple website pages.
- Collects book titles, prices, availability, and ratings.
- Handles pagination automatically.
- Exports data to CSV format.
- Stores records in a SQLite database.
- Prevents duplicate records when saving data.
- Includes automated tests to validate functionality.
- Generates an HTML test report.

## 📁 Project Structure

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

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/RachelKle/webscraping-python.git
```

Navigate to the project folder:

```bash
cd webscraping-python
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment on Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## ▶️ Run the Project

Execute the main application:

```bash
python main.py
```

The application will scrape the website and generate:

- `data/productos.csv`
- `data/productos.db`

## 🧪 Automated Testing

Run the test suite:

```bash
pytest -v
```

Generate an HTML test report:

```bash
pytest -v --html=reports/reporte.html --self-contained-html
```

Open `reports/reporte.html` in your browser to review the test results.

## ✅ Test Results

Latest successful test execution:

| Metric | Result |
|---|---:|
| Total tests | 5 |
| Passed | 5 |
| Failed | 0 |
| Execution status | PASSED |

**Test coverage includes:**

- Database insertion.
- Duplicate record prevention.
- Book title validation.
- Web scraping execution.
- Validation of required book fields.

## 🎯 QA Automation Skills Demonstrated

This project showcases practical experience with:

- Python test automation.
- Functional testing.
- Data validation.
- Database testing.
- Automated test execution.
- HTML test reporting.
- Test organization and maintainability.
- Version control with Git and GitHub.

## 🌐 Data Source

This project uses [Books to Scrape](https://books.toscrape.com/), a website designed for practicing web scraping.

## 👩‍💻 Author

**Raquel Klepache**

GitHub: [@RachelKle](https://github.com/RachelKle)

---

*Developed as part of my continuous learning journey in Python, QA Automation, and software testing.*




