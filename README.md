# Stampfolio Mobile Automation

## Tech Stack
- Python
- Pytest
- Appium
- UiAutomator2

## Test Cases

### TC001 Login Successfully
- Enter valid email
- Enter valid password
- Tap Sign In
- Verify Home Screen is displayed

### TC002 Login invalid password (More than 6 characters)
- Enter valid email
- Enter invalid password
- Tap Sign In

Expected Result:
- User remains on Login screen
- Text 'Invalid email or password.' is displayed
- 
### TC003 Login less than 6 characters password (Less than 6 characters)
- Enter valid email
- Enter password with less than 6 characters 
- Tap Sign In

Expected Result:
- User remains on Login screen
- Text 'Password must be at least 6 characters' is displayed

### TC004 Login Empty Email

Steps:
1. Leave email field empty
2. Enter valid password
3. Tap Sign In

Expected Result:
- User remains on Login screen
- Email validation message is displayed

## Installation

```bash
pip install -r requirements.txt
```

## Run Tests

```bash
pytest tests/
```

## Run Specific Test

```bash
pytest tests/test_login.py