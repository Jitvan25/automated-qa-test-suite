# Automated Web & API QA Test Suite

An automated end-to-end UI and REST API testing suite built with Python, pytest, and Playwright.

## What It Tests
- REST API Validation: Verifies HTTP status codes and JSON endpoint availability.
- End-to-End UI Flow: Automates user authentication, product navigation, and shopping cart updates in Chromium.
- HTML Reporting: Generates self-contained test execution reports.

## How to Run
    pip install pytest pytest-playwright requests pytest-html
    playwright install chromium
    pytest --html=report.html --self-contained-html
