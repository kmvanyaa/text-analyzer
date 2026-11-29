
# Text Analyzer

A simple Python application that analyzes text and generates HTML reports.

## Features

- Counts characters and words.
- Finds unique words.
- Finds the most common word.
- Generates an HTML report.

## Technologies

- Python 3.11
- Pytest
- Ruff
- GitHub Actions

## How to run

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the analyzer:

```bash
python main.py
```

Generate the HTML report:

```bash
python report.py
```

Run tests:

```bash
pytest -v
```

## Quality CI

The Quality CI workflow runs automatically on pushes and pull requests.

It checks:
- Python code quality using Ruff.
- Application functionality using Pytest.

## Project CI

The Project CI workflow runs the text analyzer and generates an HTML report.

The report is uploaded as a GitHub Actions artifact named `text-analysis-report`.

## Project development

This project was created as an individual programming assignment.
It includes automated tests, two independent CI workflows and automatic report generation.
