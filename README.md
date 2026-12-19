
# API Test Automation Suite (ATAS)

## Project Overview
ATAS is a Python-based API test automation framework developed using Pytest and Requests. It validates REST API endpoints through positive and negative test scenarios.

## Technologies Used
- Python
- Pytest
- Requests
- python-dotenv
- pytest-html

## Project Structure
```text
API_Test_Automation_Suite/
├── tests/
├── utilities/
├── config/
├── reports/
├── conftest.py
├── requirements.txt
├── pytest.ini
└── README.md
```

## Test Coverage
- GET API testing
- POST API testing
- PUT API testing
- DELETE API testing
- Positive test scenarios
- Negative test scenarios
- Parameterized testing
- Response status and data validation

## Framework Features
- Reusable API client
- Pytest fixtures
- Centralized configuration
- Environment variable management
- Logging
- HTML test reporting
- Request timeout handling

## Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Configuration

Create a `.env` file in the project root:

```text
BASE_URL=https://jsonplaceholder.typicode.com
```

## Run Tests

Run all tests:

```bash
pytest -v
```

Generate HTML report:

```bash
pytest -v --html=reports/report.html --self-contained-html
```

## Test Reports and Logs

- HTML report: `reports/report.html`
- Execution logs: `reports/atas.log`

## API Used
JSONPlaceholder – https://jsonplaceholder.typicode.com/

## Author
Sonali Birajdar
