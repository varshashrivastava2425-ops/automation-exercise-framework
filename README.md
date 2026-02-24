# Automation Exercise Framework

UI Automation Framework for https://automationexercise.com/ using Python, Playwright, and pytest.

## 🛠️ Tech Stack

- **Language:** Python 3.8+
- **Test Runner:** pytest
- **UI Automation:** Playwright
- **IDE:** PyCharm
- **Testing Frameworks:** pytest, pytest-xdist, pytest-html
- **Reporting:** HTML, JSON, Allure

## 📋 Features

- ✅ Page Object Model (POM) pattern
- ✅ Data-driven testing with parametrization
- ✅ Cross-browser testing (Chromium, Firefox, WebKit)
- ✅ Parallel test execution
- ✅ Screenshots on test failure
- ✅ Video recording
- ✅ HTML and Allure reports
- ✅ UI, API, E2E, and Functional tests
- ✅ Logging and reporting

## 📁 Project Structure

```
automation_framework/
├── __init__.py
├── setup.py
├── conftest.py
├── pytest.ini
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
├── .github/
│   └── workflows/
│       └── ci.yml
├── pages/
│   ├── __init__.py
│   ├── base_page.py
│   ├── login_page.py
│   ├── products_page.py
│   ├── signup_page.py
│   └── cart_page.py
├── tests/
│   ├── __init__.py
│   ├── test_ui_login.py
│   ├── test_ui_products.py
│   ├── test_ui_forms.py
│   ├── test_api_products.py
│   └── test_e2e_checkout.py
├── utils/
│   ├── __init__.py
│   ├── api_client.py
│   ├── data_loader.py
│   ├── logger.py
│   └── constants.py
├── test_data/
│   ├── users.csv
│   ├── test_data.json
│   └── invalid_data.csv
└── reports/ (generated)
```

## 🚀 Installation

### 1. Clone the repository
```bash
git clone <repository-url>
cd automation_framework
```

### 2. Create virtual environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
playwright install
```

### 4. Setup environment variables
```bash
cp .env.example .env
```

## ▶️ Running Tests

### Run all tests
```bash
pytest
```

### Run tests on specific browser
```bash
pytest --browser=chromium
pytest --browser=firefox
pytest --browser=webkit
```

### Run tests in headless mode
```bash
pytest --headless
```

### Run specific test file
```bash
pytest tests/test_ui_login.py
```

### Run specific test class
```bash
pytest tests/test_ui_login.py::TestLogin
```

### Run specific test case
```bash
pytest tests/test_ui_login.py::TestLogin::test_login_with_valid_credentials
```

### Run tests with specific marker
```bash
pytest -m ui
pytest -m api
pytest -m e2e
pytest -m smoke
```

### Run tests in parallel
```bash
pytest -n 4
```

### Run tests with Allure reporting
```bash
pytest --alluredir=allure-results
```

### Run tests with HTML report
```bash
pytest --html=reports/report.html --self-contained-html
```

## 📊 Viewing Reports

### HTML Report
```bash
# Open reports/report.html in browser
```

### Allure Report
```bash
allure serve allure-results
```

## 📹 Artifacts

- **Screenshots:** `screenshots/` - Saved on test failure
- **Videos:** `videos/` - Recording of test execution
- **HAR Files:** `har/` - Network activity recording
- **Logs:** `logs/` - Test execution logs

## 🔧 Configuration

Edit `.env` to customize:
- BASE_URL
- BROWSER
- HEADLESS mode
- TIMEOUT values

Edit `utils/constants.py` for:
- Default settings
- Application URLs
- API endpoints

## 📝 Writing New Tests

### 1. Create Page Object
```python
from pages.base_page import BasePage

class NewPage(BasePage):
    ELEMENT_LOCATOR = "selector"
    
    def do_action(self):
        self.click(self.ELEMENT_LOCATOR)
```

### 2. Create Test
```python
import pytest
from pages.new_page import NewPage

@pytest.mark.ui
class TestNewFeature:
    @pytest.fixture(autouse=True)
    def setup(self, page):
        self.new_page = NewPage(page)
    
    def test_something(self, page):
        self.new_page.do_action()
        assert True
```

## 🐛 Troubleshooting

### Browsers not installed
```bash
playwright install
```

### Import errors
```bash
pip install -e .
```

### Clear PyCharm cache
```
File → Invalidate Caches
```

### Test hangs
Increase timeout in `utils/constants.py`

## 📚 Resources

- [Playwright Documentation](https://playwright.dev/python/)
- [pytest Documentation](https://docs.pytest.org/)
- [Automation Exercise](https://automationexercise.com/)

## 👥 Contributing

1. Create a new branch for features
2. Follow existing code structure
3. Write tests for new features
4. Submit pull request

## 📄 License

MIT License

---

**Happy Testing! 🚀**