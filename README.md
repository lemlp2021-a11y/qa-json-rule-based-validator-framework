# QA JSON Validator – Rule-Based Payload Testing Framework

## Overview
This project is a **rule-based JSON payload validator** built in Python.  
It simulates how QA engineers validate API request bodies by applying predefined validation rules to multiple payloads and producing structured test results.

The goal of the project is **learning and demonstrating automation testing fundamentals**, including:
- Separation of concerns
- Rule-driven validation
- Automated test execution
- Result logging and reporting

This is **not a production framework**, but a clean, scalable learning project that reflects how real QA automation tools are structured.

---

## What the Project Does
- Loads **test payloads** from a JSON file
- Loads **validation rules** from a JSON configuration
- Applies validators dynamically using rule names
- Logs pass/fail results for each validation
- Generates:
  - Console output
  - Log file
  - CSV summary report

Each payload is tested **automatically**, without writing hard-coded `if` statements for every field.