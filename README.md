# Python API Testing Automation Framework

## Overview

A Python-based API testing automation framework built using **Requests** and **Pytest**. The project focuses on validating REST API endpoints through automated positive, negative, and data-validation test scenarios.

## Tech Stack

- Python
- Requests
- Pytest
- Git and GitHub
- REST APIs
- JSON

## Project Structure

```text
python_api_testing/
│
├── tests/
│   ├── test_get.py
│   ├── test_post.py
│   ├── test_put.py
│   ├── test_patch.py
│   └── test_delete.py
│
├── test_data/
│   └── test_data.json
│
├── utils/
│   ├── __init__.py
│   └── helpers.py
│
├── conftest.py
├── pytest.ini
├── requirements.txt
└── README.md
```

## API Under Test

**ReqRes:** https://reqres.in/

The project uses ReqRes public API endpoints to test REST API operations.

## Test Coverage

### GET Requests
- Retrieve a list of users.
- Retrieve an individual user.
- Validate response status codes.
- Validate JSON response structure.
- Validate response fields and data types.
- Test valid and invalid user IDs.
- Use Pytest parameterization.

### POST Requests
- Create a new user.
- Validate request payload.
- Validate response body.
- Verify generated ID and creation timestamp.

*POST implementation is currently in progress.*

### Planned Coverage
- PUT and PATCH request validation.
- DELETE request validation.
- Authentication and authorization.
- Negative testing and error handling.
- Reusable fixtures and helper functions.
- HTML test reporting.

## Installation

Clone the repository:

```bash
git clone <your-github-repository-url>
cd python_api_testing
```

Create a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Running Tests

Run the complete test suite:

```bash
pytest -v
```

Run a specific test file:

```bash
pytest tests/test_get.py -v
```

Display print output:

```bash
pytest -s -v
```

## Notes

- ReqRes is a public demo API and may impose request limits.
- Resource creation and other write operations may be simulated rather than permanently persisted.
- Test execution results will be documented after successful execution and verification.

## Project Status

**In Development**

The framework is being developed incrementally, with additional HTTP methods, reusable components, and reporting capabilities planned.
