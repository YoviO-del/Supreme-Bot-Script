# Browser Automation Bot

A Python-based browser automation tool built with Selenium WebDriver that demonstrates
advanced web interaction techniques including dynamic element handling, iframe navigation,
and automated form completion.

## Technical Highlights

- Dynamic element detection using Selenium WebDriverWait and Expected Conditions
- Iframe context switching with partial ID matching for handling embedded payment forms
- Automated multi-step form completion across complex page navigation flows
- XPath-based element selection for interacting with dynamically rendered content
- Exception handling for robust execution in time-sensitive environments

## Tech Stack

- Python
- Selenium WebDriver
- Chrome WebDriver

## Features

- Automated product selection and cart management
- Multi-step checkout form automation
- Dynamic iframe detection and context switching for embedded form fields
- Configurable user and payment details via environment variables

## Setup

1. Install dependencies:
pip install selenium

2. Set environment variables:
FIRST_NAME=yourname
LAST_NAME=yourlastname
EMAIL=youremail
ADDRESS=youraddress
CITY=yourcity
POSTAL_CODE=yourzip
PHONE=yourphone

3. Run:
python bot.py

## Skills Demonstrated

- Web automation and browser control
- Handling complex DOM structures and embedded iframes
- Writing reusable, modular Python functions
- Robust error handling in dynamic web environments 
