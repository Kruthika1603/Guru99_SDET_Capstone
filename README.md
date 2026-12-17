# Guru99 Bank – Selenium Automation Testing

## Project Overview

This project is developed as part of the Skill Up – SDET Track – Bronze Badge.

The project automates the testing of the Guru99 Bank web application using Python, Selenium WebDriver and Pytest.

It follows the Page Object Model (POM) design pattern to maintain reusable and organized automation code.

## Technologies Used

- Python
- Selenium WebDriver
- Pytest
- OpenPyXL
- Python-dotenv
- Visual Studio Code

## Application Under Test

Guru99 Bank Demo Application

https://demo.guru99.com/V4/

## Project Structure

```text
Guru99_SDET_Capstone/
│
├── pages/
│   ├── login_page.py
│   └── manager_page.py
│
├── utilities/
│   ├── config.py
│   └── utility.py
│
├── test_cases/
│   ├── test_login.py
│   └── test_manager.py
│
├── screenshots/
├── reports/
│
├── conftest.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Test Cases Implemented

| Test ID | Test Scenario |
|---|---|
| TC01 | Verify Login Page Title |
| TC02 | Verify Login Page UI Elements |
| TC03 | Verify Successful Login using Excel Test Data |
| TC04 | Verify Manager Home Page Title |
| TC05 | Verify Manager Page Links |

## Browser Compatibility

The automation framework supports:

- Google Chrome
- Microsoft Edge

The browser can be selected through the `.env` configuration file.

## Test Execution

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project

```bash
cd Guru99_SDET_Capstone
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure the environment

Create a local `.env` file using `.env.example`.

Add the application URL, browser selection and expected page titles.

### 7. Configure test data

Create `TestData.xlsx` in the project root and enter your own Guru99 login credentials.

### 8. Execute the test cases

```bash
pytest -v test_cases/
```

## Test Evidence

Screenshots of the application and test execution are available in the `screenshots` folder.

## Framework Design

The project uses the Page Object Model (POM) approach:

- Page classes contain locators and webpage actions.
- Utility classes handle Excel test data.
- Pytest fixtures manage browser initialization and closure.
- Test cases contain assertions to validate application behavior.

## Author

Name: Kruthika G
SAP ID: 56034810
Developed as part of the Skill Up – SDET Track – Bronze Badge.
