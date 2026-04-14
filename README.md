## Hudl Login Automation - QA Take Home Assessment

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Pytest](https://img.shields.io/badge/Tested%20with-Pytest-green)
![Selenium](https://img.shields.io/badge/Automation-Selenium-orange)

This project was completed as part of a QA take-home assessment.

## Overview

This project is an end-to-end UI automation suite for the Hudl login flow using Python, Selenium, and Pytest.

The goal of this project is to demonstrate real-world QA thinking, focusing on validating user behavior and system responses rather than simply checking UI elements.

## Testing Approach

I approached this take home test from a user-centric QA perspective, ensuring that both successful and failure scenarios are validated in a meaninful way.

Instead of verifying only element visibility, the tests focus on:

- Authentication outcomes (success vs failure)
- User-facing validation messages
- Expected application behavior under different conditions

## Tech Stack

- Python 3.12.1
- Selenium WebDriver
- Pytest
- ChromeDriver

## Project Structure

```bash
hudl-login-automation/
├── pages/
│   ├── login_page.py
│   └── home_page.py
├── tests/
│   └── test_login.py
├── conftest.py
├── requirements.txt
└── README.md
```

## Design Decisions

**Page Object Model (POM)**
My project uses the Page Object Model to:

- Seperate test logic from UI interactions
- Improve readability and maintainability
- Centralize locators

**Explicit Waits**
All interactions use explicit waits to ensure reliability and avoid flaky tests.

**Meaningful Assertions**
Assertions validate user-facing outcomes rather than relying on low-value checks such as element visbility alone.

## Test Coverage

- **Successful Login**
  - Logs in with valid credentials
  - Verifies navigation to the authenticated home page
- **Invalid Password**
  - Attempts login with valid email and incorrect password - Verifies authentication error message is displayed
- **Empty Email**
  - Attempts to continue without entering an email - Verifies validation error is displayed
- **Empty Password**
  - Enters email but does not enter a password - Verifies password validation error is displayed

## What This Demonstrates

- Ability to test positive and negative user flows
- Understanding of client-side vs server-side validation
- Clean test architecture using Page Object Model
- Focus on maintainability and readability
- Uses of explicit waits for stability

## Setup Instructions

- Clone the repository

```bash
  git clone https://github.com/brianoboyletest/hudl-login-automation.git
  cd hudl-login-automation
```

- Create a virtual environment

```bash
  python -m venv venv
  source venv/bin/activate
```

- Install dependencies

```bash
  pip install -r requirements.txt
```

- Set environment variables

```bash
  export HUDL_EMAIL="your_email"
  export HUDL_PASSWORD="your_password"
```

- Run tests

```bash
  pytest -v
```

- Expected Result

```bash
  4 passed in ~XX seconds
```

## Future Improvements

- Add test reporting (ALLure/HTML reports)
- CI/CD integration (GitHub Actions)
- Cross-browser testing
- Expand coverage beyond login flows

## Final Thoughts

My project is intentionally focused on quality over quantity, demonstrating how to:

- Validate real user scenarios
- Structure automation cleanly
- Write maintainable and meaninful tests
