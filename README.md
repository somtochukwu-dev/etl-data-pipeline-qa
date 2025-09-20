# ETL Data Pipeline QA

This project simulates a mini ETL (Extract, Transform, Load) pipeline and validates it with automated tests.

## 📌 Features
- **Extract**: Load CSV into Pandas
- **Transform**: Clean + validate schema, drop bad data, standardize emails
- **Load**: Insert cleaned data into SQLite database
- **Testing**: Pytest suite with 90%+ coverage, including:
  - Parametrized tests
  - Edge cases
  - Negative tests (invalid paths, empty DataFrames)
- **CI/CD**: GitHub Actions pipeline with coverage reporting

## 🚀 Quickstart
```bash
# Install dependencies
pip install -r requirements.txt -r requirements-dev.txt

# Run tests with coverage
pytest --cov=etl
