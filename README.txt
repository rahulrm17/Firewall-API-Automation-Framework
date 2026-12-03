# Firewall API Test Automation Framework

## 1. Project Overview

This project is a Python-based API test automation framework developed to validate simulated firewall API operations.

The project uses a mock firewall API built with Flask and Playwright API testing to simulate firewall-related operations without requiring an actual firewall device.

It demonstrates practical API testing concepts, including positive testing, negative testing, authentication validation, response validation, and HTTP methods.

**Note:** This is a simulated firewall testing project. It is not directly integrated with a real firewall or real API.

## 2. Technologies Used

- Python
- Playwright
- Pytest
- Flask
- pytest-html
- Python Logging

## 3. Project Structure

playwrigt_api_project/
│
├── mock_firewall/
│   ├── app.py
│   └── firewall_data.py
│
├── tests/
│   ├── conftest.py
│   └── test_firewall_api.py
│
├── reports/
│   ├── execution.log
│   └── report.html
│
├── logger_config.py
├── requirements.txt
├── pytest.ini
└── README.txt
```

## 4. Features Implemented

### Firewall Information Validation
- Validate firewall device information.
- Verify hostname, device ID, model and PAN-OS version in the simulated response.

### Interface Status Validation
- Validate interface details.
- Verify interface names and operational status.

### High Availability (HA) Validation
- Validate simulated HA configuration.
- Verify local and peer firewall states.

### Authentication Testing
- Validate successful authentication.
- Verify unauthorized requests are rejected.

### Firewall Rule Management
- POST: Test firewall rule creation.
- PUT: Test firewall rule updates.
- DELETE: Test firewall rule deletion responses.

Note: Rule management endpoints currently simulate API responses and do not persist actual configuration changes.

### Negative Testing
- Validate invalid device requests.
- Verify missing mandatory fields.
- Validate incorrect authentication.

### Response Time Validation
- Measure API response time against a defined test threshold.

### Test Reporting and Logging
- Generate HTML test execution reports.
- Maintain execution logs using Python logging.
- Use Pytest markers and keyword selection to execute specific tests.

## 5. Installation

Install the required packages:

```bash
pip install flask pytest playwright pytest-html
```

## 6. Running the Project

### Step 1: Start the Mock Firewall API Server

```bash
python mock_firewall/app.py
```

The server runs locally at:

```text
http://127.0.0.1:5000
```

Keep the server running while executing tests.

### Step 2: Execute All Tests

Open another terminal and run:

```bash
python -m pytest -v -s
```

### Step 3: Execute a Specific Test

```bash
python -m pytest -v -s -k ha_status
```

### Step 4: Generate an HTML Report

```bash
python -m pytest -v -s --html=reports/report.html --self-contained-html
```

## 7. Learning Outcomes

- Understanding REST API testing concepts.
- Working with Playwright APIRequestContext.
- Writing API test cases using Pytest.
- Performing positive and negative testing.
- Validating HTTP status codes and JSON responses.
- Using fixtures and parameterization.
- Generating HTML reports.
- Implementing execution logging.
- Understanding basic firewall-related API scenarios.

## 8. Future Enhancements

- Integrate approved real firewall API endpoints in a separate test environment.
- Add more firewall configuration validation scenarios.
- Improve test data management.
- Add API response schema validation.

## 9. Project Disclaimer

This project uses a locally hosted Flask mock server with simulated firewall data and endpoints. It is intended for learning and demonstrating API automation skills. It does not perform actual PAN-OS device testing.