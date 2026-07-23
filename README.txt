# API Automation Framework
*Get you own free API key at https://app.reqres.in/

Below is a
Python-based REST API automation framework built using **Pytest** and **Requests**.

This project demonstrates reusable API automation by implementing CRUD operations, response validation, performance validation, and HTML reporting.

---

## Tech Stack

- Python
- Requests
- Pytest
- Pytest HTML Report

---

## Project Structure

```
API_AUTOMATION/
│
├── api/
│   ├── base_api.py
│   └── users_api.py
│
├── tests/
│   ├── test_users.py
│   ├── test_create_user.py
│   ├── test_update_user.py
│   ├── test_delete_user.py
│   ├── test_response_headers.py
│   └── test_performance.py
│
├── reports/
│
├── requirements.txt
└── README.md
```

---

## Features

- Reusable Base API class
- GET Users
- GET Single User
- Create User (POST)
- Update User (PUT)
- Delete User (DELETE)
- Status Code Validation
- JSON Response Validation
- Response Header Validation
- Response Time Validation
- HTML Test Reports

---

## Test Coverage

✔ Get All Users

✔ Get Single User

✔ Invalid User (404)

✔ Create User

✔ Update User

✔ Delete User

✔ Response Headers

✔ Response Time

✔ JSON Validation

---

## Install

```bash
pip install -r requirements.txt
```

---

## Run All Tests

```bash
pytest
```

---

## Generate HTML Report

```bash
pytest --html=reports/report.html --self-contained-html
```

---

## Sample Result

```
10 Tests
10 Passed
0 Failed
```

---

## Framework Design

- Page-independent API architecture
- Reusable BaseAPI
- Separate API classes
- Clean test organization
- Easy to extend with new endpoints

---

## Future Improvements

- Pytest Fixtures
- Parameterized Tests
- JSON Schema Validation
- Environment Configuration
- CI/CD using GitHub Actions
- Allure Reporting