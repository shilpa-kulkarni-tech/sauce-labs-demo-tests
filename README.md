# Sauce Labs Demo App - Test Automation Framework

## 📱 Overview
This project provides comprehensive automated testing for the Sauce Labs My Demo App on both Android and iOS platforms using Python, Appium, pytest, and BrowserStack cloud infrastructure. The framework implements industry best practices including Page Object Model, explicit waits, comprehensive reporting, and cross-platform compatibility.

## 🚀 Key Features
- **Page Object Model (POM)** architecture for maintainable test code
- **Cross-platform support** for Android and iOS devices
- **BrowserStack cloud integration** for scalable device testing
- **Comprehensive reporting** with Allure and HTML reports
- **Automatic screenshot capture** on test failures
- **Explicit waits** with no hard sleeps for reliable test execution
- **Stable locators** using accessibility IDs and robust XPath selectors
- **Parallel test execution** support
- **CI/CD integration** with GitHub Actions
- **Docker support** for containerized execution
- **Environment-specific configurations**
- **Data-driven testing** capabilities

## 📋 Test Coverage

### 🔐 Authentication & Login Functionality
- ✅ **Valid Login**: Test successful login with correct credentials
- ✅ **Invalid Login**: Test login failure with incorrect credentials
- ✅ **Empty Credentials**: Test validation with empty username/password
- ✅ **Password Masking**: Verify password field is masked
- ✅ **Login Form Validation**: Test field validation and error messages
- ✅ **Session Management**: Test login persistence and timeout
- ✅ **Logout Functionality**: Test complete logout flow
- ✅ **Login State Persistence**: Test app state after logout

### 🛍️ Product Catalog Management
- ✅ **Catalog Display**: Verify product catalog loads and displays correctly
- ✅ **Product Information**: Validate product names, prices, and images
- ✅ **Product Navigation**: Test navigation between catalog and product details
- ✅ **Product Search**: Test product search functionality (if available)
- ✅ **Category Filtering**: Test product category filters
- ✅ **Product Images**: Verify product images load correctly
- ✅ **Price Display**: Validate price formatting and currency
- ✅ **Product Availability**: Test out-of-stock scenarios

### 🛒 Shopping Cart Functionality
- ✅ **Add to Cart**: Test adding single and multiple products
- ✅ **Cart Display**: Verify cart shows correct product information
- ✅ **Quantity Management**: Test quantity increase/decrease
- ✅ **Remove from Cart**: Test product removal from cart
- ✅ **Cart Persistence**: Test cart state across app sessions
- ✅ **Empty Cart State**: Verify empty cart displays appropriate message
- ✅ **Cart Badge**: Test cart item count badge accuracy
- ✅ **Cart Total**: Verify cart total calculation
- ✅ **Continue Shopping**: Test return to catalog from cart

### 📊 Sorting & Filtering
- ✅ **Price Sorting**: Test ascending and descending price sort
- ✅ **Name Sorting**: Test alphabetical product name sorting
- ✅ **Sort Persistence**: Test sort state maintenance
- ✅ **Sort Accuracy**: Verify correct sorting order
- ✅ **Multiple Sort Operations**: Test consecutive sorting operations
- ✅ **Default Sort Order**: Test initial sort state

### 🔄 End-to-End Workflows
- ✅ **Complete Shopping Flow**: Login → Browse → Add to Cart → Checkout
- ✅ **Multiple Product Workflow**: Add multiple products and verify cart
- ✅ **Search and Purchase**: Search product and complete purchase flow
- ✅ **Cross-Platform Consistency**: Verify same behavior on Android/iOS

### 💨 Smoke Tests
- ✅ **App Launch**: Verify app starts successfully
- ✅ **Basic Navigation**: Test core navigation flows
- ✅ **Critical Path**: Test most important user journeys
- ✅ **Performance**: Basic performance validation

## 🏗️ Architecture & Design

### Page Object Model Structure
```
pages/
├── base_page.py           # Common functionality for all pages
├── login_page.py          # Login screen interactions
├── product_catalog_page.py # Product listing and navigation
├── product_details_page.py # Individual product view
└── cart_page.py           # Shopping cart management
```

### Test Organization
```
tests/
├── test_login.py          # Authentication tests
├── test_product_catalog.py # Product browsing tests
├── test_cart.py           # Shopping cart tests
├── test_sorting.py        # Sorting functionality tests
└── test_e2e_workflow.py   # End-to-end scenarios
```

### Configuration Management
```
config/
└── config.py              # Centralized configuration
    ├── BrowserStack settings
    ├── Device capabilities
    ├── Test data
    ├── Timeouts and waits
    └── App configurations
```

## 📁 Complete Project Structure
```
sauce_labs_demo_app_tests/
├── .github/
│   └── workflows/
│       └── mobile_tests.yml        # GitHub Actions CI/CD
├── config/
│   ├── __init__.py
│   └── config.py                   # Test configuration and credentials
├── pages/
│   ├── __init__.py
│   ├── base_page.py                # Base page with common functionality
│   ├── login_page.py               # Login page object model
│   ├── product_catalog_page.py     # Product catalog page object model
│   ├── product_details_page.py     # Product details page object model
│   └── cart_page.py                # Shopping cart page object model
├── tests/
│   ├── __init__.py
│   ├── test_login.py               # Login functionality tests
│   ├── test_product_catalog.py     # Product catalog tests
│   ├── test_cart.py                # Shopping cart tests
│   ├── test_sorting.py             # Sorting functionality tests
│   └── test_e2e_workflow.py        # End-to-end workflow tests
├── utils/
│   ├── __init__.py
│   └── driver_factory.py           # WebDriver factory for different platforms
├── allure-results/                 # Allure test results (generated)
├── reports/                        # HTML test reports (generated)
├── screenshots/                    # Screenshots on failures (generated)
├── .env.example                    # Environment variables template
├── .gitignore                      # Git ignore file
├── conftest.py                     # Pytest fixtures and configuration
├── pytest.ini                     # Pytest configuration
├── requirements.txt                # Python dependencies
├── setup.py                        # Project setup script
├── run_tests.sh                    # Linux/Mac test execution script
├── run_tests.bat                   # Windows test execution script
└── README.md                       # This documentation
```

## 🛠️ Prerequisites & Requirements

### System Requirements
- **Python 3.8+** (Python 3.9+ recommended)
- **Git** for version control
- **Internet connection** for BrowserStack cloud testing
- **Java 8+** (optional, for Allure reporting)

### BrowserStack Account
1. **Create Account**: Sign up at [BrowserStack](https://www.browserstack.com/)
2. **Get Credentials**: Obtain your username and access key
3. **App Upload**: Upload the Sauce Labs Demo App (or use pre-uploaded versions)

### Development Environment
- **IDE**: PyCharm, VS Code, or any Python IDE
- **Terminal**: Command line access
- **Browser**: For viewing HTML reports

## 🚀 Quick Start Guide

### 1. Clone and Setup
```bash
# Clone the repository
git clone <repository-url>
cd sauce_labs_demo_app_tests

# Run setup script
python setup.py

# Or manual setup:
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Configure BrowserStack
```bash
# Set environment variables
export BROWSERSTACK_USERNAME="your_browserstack_username"
export BROWSERSTACK_ACCESS_KEY="your_browserstack_access_key"

# Or create .env file from template
cp .env.example .env
# Edit .env with your credentials
```

### 3. Run Tests
```bash
# Quick test run
./run_tests.sh android

# Or manual execution
pytest tests/ --platform=android -v
```

## 📱 Device Configuration

### Android Configuration
```python
ANDROID_CAPABILITIES = {
    "platformName": "Android",
    "platformVersion": "13.0",
    "deviceName": "Samsung Galaxy S23",
    "app": "bs://c700ce60cf13ae8ed97705a55b8e022f13c5827c",
    "automationName": "UiAutomator2",
    "browserstack.debug": True,
    "browserstack.appiumLogs": True,
    "browserstack.networkLogs": True,
    "project": "Sauce Labs Demo App Tests",
    "build": "Python Appium Tests",
    "name": "Android Test"
}
```

### iOS Configuration
```python
IOS_CAPABILITIES = {
    "platformName": "iOS",
    "platformVersion": "16",
    "deviceName": "iPhone 14",
    "app": "bs://444bd0308813ae0dc236f8cd461c02d3afa7901d",
    "automationName": "XCUITest",
    "browserstack.debug": True,
    "browserstack.appiumLogs": True,
    "browserstack.networkLogs": True,
    "project": "Sauce Labs Demo App Tests",
    "build": "Python Appium Tests",
    "name": "iOS Test"
}
```

### Custom Device Configuration
You can customize device configurations in `config/config.py`:
- **Device Models**: iPhone, Samsung, Google Pixel, etc.
- **OS Versions**: iOS 14-16, Android 10-13
- **Screen Resolutions**: Various device sizes
- **Network Conditions**: 3G, 4G, WiFi simulation

## 🧪 Test Execution

### Basic Test Commands
```bash
# Run all tests on Android
pytest tests/ --platform=android -v

# Run all tests on iOS
pytest tests/ --platform=ios -v

# Run specific test file
pytest tests/test_login.py --platform=android -v

# Run tests with markers
pytest tests/ -m "smoke" --platform=android -v

# Run tests in parallel (requires pytest-xdist)
pytest tests/ --platform=android -n 3 -v
```

### Advanced Test Execution
```bash
# Run with custom HTML report
pytest tests/ --platform=android --html=custom_report.html --self-contained-html

# Run with Allure reporting
pytest tests/ --platform=android --alluredir=allure-results
allure serve allure-results

# Run with verbose output
pytest tests/ --platform=android -v -s

# Run with specific timeout
pytest tests/ --platform=android --timeout=300

# Run with custom markers
pytest tests/ -m "not slow" --platform=android
```

### Platform-Specific Testing
```bash
# Test script execution
./run_tests.sh android           # Android only
./run_tests.sh ios              # iOS only
./run_tests.sh both             # Both platforms

# Windows batch execution
run_tests.bat android
run_tests.bat ios
```

## 📊 Test Reporting

### HTML Reports
- **Location**: `reports/report_<platform>.html`
- **Features**: Test results, screenshots, execution time
- **Self-contained**: Embeds all assets for easy sharing

### Allure Reports
```bash
# Generate Allure report
allure generate allure-results --clean -o allure-report

# Serve report locally
allure serve allure-results

# Open existing report
allure open allure-report
```

**Allure Features**:
- 📈 Test trends and statistics
- 📷 Screenshot attachments
- 📋 Step-by-step execution details
- 🏷️ Test categorization and filtering
- 📊 Environment information
- 🔄 Historical test data

### Screenshot Capture
- **Automatic**: On test failures
- **Manual**: Using `page.take_screenshot("name")`
- **Location**: `screenshots/` directory
- **Format**: PNG with timestamp

## 🎯 Test Data Management

### Built-in Test Data
```python
# Valid credentials
VALID_CREDENTIALS = {
    "username": "bob@example.com",
    "password": "10203040"
}

# Invalid credentials
INVALID_CREDENTIALS = {
    "username": "invalid@example.com",
    "password": "wrongpassword"
}
```

### Custom Test Data
Create data files for different test scenarios:
```python
# tests/data/test_users.py
TEST_USERS = {
    "standard_user": {
        "username": "standard@example.com",
        "password": "secret_sauce"
    },
    "locked_user": {
        "username": "locked_out_user@example.com",
        "password": "secret_sauce"
    }
}
```

### Environment-Specific Data
Configure different data sets for various environments:
- **Development**: Test data for dev environment
- **Staging**: Staging-specific test data
- **Production**: Production-safe test data

## 🔧 Advanced Configuration

### Custom Capabilities
```python
# Add custom capabilities in config.py
CUSTOM_CAPABILITIES = {
    "browserstack.geoLocation": "US",
    "browserstack.timezone": "UTC",
    "browserstack.enableCameraImageInjection": True,
    "browserstack.appiumLogs": True
}
```

### Network Simulation
```python
# Network conditions
NETWORK_CONDITIONS = {
    "3g": "3g-good",
    "4g": "4g-lte-good", 
    "wifi": "wifi-good",
    "offline": "no-network"
}
```

### Performance Testing
```python
# Performance capabilities
PERFORMANCE_CAPS = {
    "browserstack.enableCameraImageInjection": True,
    "browserstack.captureScreenshots": True,
    "browserstack.enableMediaInjection": True
}
```

## 🔄 Continuous Integration

### GitHub Actions
The project includes a complete CI/CD pipeline:
- **Multi-platform testing**: Android and iOS
- **Smoke test execution**: Quick validation
- **Artifact collection**: Reports and screenshots
- **Allure report generation**: Comprehensive reporting
- **GitHub Pages deployment**: Report hosting

### Jenkins Integration
```groovy
pipeline {
    agent any
    
    environment {
        BROWSERSTACK_USERNAME = credentials('browserstack-username')
        BROWSERSTACK_ACCESS_KEY = credentials('browserstack-access-key')
    }
    
    stages {
        stage('Setup') {
            steps {
                sh 'python -m venv venv'
                sh 'source venv/bin/activate && pip install -r requirements.txt'
            }
        }
        
        stage('Test Android') {
            steps {
                sh 'source venv/bin/activate && pytest tests/ --platform=android --alluredir=allure-results'
            }
        }
        
        stage('Test iOS') {
            steps {
                sh 'source venv/bin/activate && pytest tests/ --platform=ios --alluredir=allure-results'
            }
        }
        
        stage('Generate Report') {
            steps {
                allure([
                    includeProperties: false,
                    jdk: '',
                    properties: [],
                    reportBuildPolicy: 'ALWAYS',
                    results: [[path: 'allure-results']]
                ])
            }
        }
    }
    
    post {
        always {
            archiveArtifacts artifacts: 'reports/*, screenshots/*', fingerprint: true
        }
    }
}
```

### Docker Support
```dockerfile
# Dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

CMD ["pytest", "tests/", "--platform=android", "-v"]
```

## 🐛 Debugging & Troubleshooting

### Common Issues & Solutions

#### 1. BrowserStack Connection Issues
```bash
# Test connectivity
curl -u "$BROWSERSTACK_USERNAME:$BROWSERSTACK_ACCESS_KEY" \
  https://api.browserstack.com/app-automate/plan.json

# Verify credentials
echo $BROWSERSTACK_USERNAME
echo $BROWSERSTACK_ACCESS_KEY
```

#### 2. Element Location Issues
```python
# Enable debug logging
import logging
logging.basicConfig(level=logging.DEBUG)

# Multiple locator strategies
def find_element_robust(self, primary_locator, fallback_locators):
    try:
        return self.find_element(primary_locator)
    except:
        for fallback in fallback_locators:
            try:
                return self.find_element(fallback)
            except:
                continue
        raise ElementNotFoundError("All locator strategies failed")
```

#### 3. Timeout Issues
```python
# Increase timeouts in config.py
IMPLICIT_WAIT = 15
EXPLICIT_WAIT = 30

# Custom wait conditions
def wait_for_element_with_retry(self, locator, retries=3):
    for attempt in range(retries):
        try:
            return self.wait_for_element_visible(locator)
        except TimeoutException:
            if attempt == retries - 1:
                raise
            time.sleep(2)
```

#### 4. App State Issues
```python
# Reset app state
def reset_app(self):
    self.driver.reset()
    
# Clear app data
def clear_app_data(self):
    self.driver.terminate_app("com.saucelabs.mydemoapp.android")
    self.driver.activate_app("com.saucelabs.mydemoapp.android")
```

### Debug Mode
```bash
# Run with debug output
pytest tests/ --platform=android -v -s --log-cli-level=DEBUG

# Capture more screenshots
pytest tests/ --platform=android --capture=no

# Run single test with debug
pytest tests/test_login.py::TestLogin::test_valid_login --platform=android -v -s
```

### BrowserStack Debugging
- **Video Recording**: Available in BrowserStack dashboard
- **Network Logs**: Enabled in capabilities
- **Appium Logs**: Captured automatically
- **Console Logs**: Available for web contexts

## 📈 Performance & Optimization

### Test Execution Optimization
```python
# Parallel execution
pytest tests/ --platform=android -n 3

# Skip slow tests in CI
@pytest.mark.slow
def test_comprehensive_flow():
    pass

# CI execution
pytest tests/ -m "not slow" --platform=android
```

### Resource Management
```python
# Efficient driver management
@pytest.fixture(scope="session")
def shared_driver():
    driver = create_driver()
    yield driver
    driver.quit()

# Memory optimization
def cleanup_after_test(self):
    self.driver.execute_script("mobile: clearApp")
```

### BrowserStack Optimization
- **Session Management**: Proper session cleanup
- **Parallel Limits**: Respect BrowserStack parallel limits
- **Resource Usage**: Monitor BrowserStack usage
- **Queue Management**: Handle queue timeouts

## 🔒 Security & Best Practices

### Credential Management
```bash
# Use environment variables
export BROWSERSTACK_USERNAME="username"
export BROWSERSTACK_ACCESS_KEY="access_key"

# Use .env files (not committed)
echo ".env" >> .gitignore

# Use CI/CD secrets
# GitHub: Repository Settings > Secrets
# Jenkins: Manage Jenkins > Credentials
```

### Test Data Security
```python
# Mask sensitive data in logs
def mask_password(password):
    return "*" * len(password)

# Use test-specific data
TEST_DATA = {
    "safe_username": "test@example.com",
    "safe_password": "test_password_123"
}
```

### Code Quality
```bash
# Install development dependencies
pip install black flake8 pytest-cov

# Format code
black .

# Lint code
flake8 .

# Test coverage
pytest --cov=pages tests/
```

## 📚 API Integration

### BrowserStack API Usage
```python
import requests

class BrowserStackAPI:
    def __init__(self, username, access_key):
        self.auth = (username, access_key)
        self.base_url = "https://api.browserstack.com"
    
    def get_session_details(self, session_id):
        url = f"{self.base_url}/app-automate/sessions/{session_id}.json"
        response = requests.get(url, auth=self.auth)
        return response.json()
    
    def get_builds(self):
        url = f"{self.base_url}/app-automate/builds.json"
        response = requests.get(url, auth=self.auth)
        return response.json()
```

### Test Result Integration
```python
# Update test status
def mark_test_status(session_id, status, reason=""):
    url = f"https://api.browserstack.com/app-automate/sessions/{session_id}.json"
    data = {"status": status, "reason": reason}
    requests.put(url, json=data, auth=auth)
```

## 🎓 Learning Resources

### Appium Documentation
- [Appium Official Docs](http://appium.io/docs/en/about-appium/intro/)
- [Appium Python Client](https://github.com/appium/python-client)

### BrowserStack Resources
- [BrowserStack App Automate](https://www.browserstack.com/app-automate)
- [BrowserStack Documentation](https://www.browserstack.com/docs)

### Testing Best Practices
- [Page Object Model](https://selenium-python.readthedocs.io/page-objects.html)
- [pytest Documentation](https://docs.pytest.org/)
- [Allure Framework](https://docs.qameta.io/allure/)

## 🤝 Contributing

### Development Setup
```bash
# Fork and clone the repository
git clone https://github.com/your-username/sauce-labs-demo-tests.git
cd sauce-labs-demo-tests

# Create feature branch
git checkout -b feature/new-test-scenario

# Install development dependencies
pip install -r requirements-dev.txt

# Run tests to ensure everything works
pytest tests/ --platform=android
```

### Code Standards
- **PEP 8**: Python coding standards
- **Type Hints**: Use type annotations
- **Docstrings**: Document all functions and classes
- **Comments**: Clear and concise comments
- **Error Handling**: Proper exception handling

### Pull Request Process
1. **Create Issue**: Describe the feature/bug
2. **Fork Repository**: Create your own fork
3. **Create Branch**: Feature-specific branch
4. **Write Tests**: Test your changes
5. **Update Documentation**: Update README if needed
6. **Submit PR**: Clear description and test results

## 📞 Support & Community

### Getting Help
For issues and questions:
1. **Check Documentation**: Review this README and troubleshooting section
2. **Search Issues**: Look for existing GitHub issues
3. **BrowserStack Support**: Check BrowserStack documentation and support
4. **Create Issue**: Open a new issue with detailed information

### Issue Reporting Template
```markdown
**Environment:**
- OS: [macOS/Windows/Linux]
- Python Version: [3.8/3.9/3.10]
- Platform: [Android/iOS]
- Device: [Device model and OS version]

**Description:**
[Clear description of the issue]

**Steps to Reproduce:**
1. Step 1
2. Step 2
3. Step 3

**Expected Behavior:**
[What you expected to happen]

**Actual Behavior:**
[What actually happened]

**Screenshots/Logs:**
[Attach relevant screenshots and log files]
```

### Community Guidelines
- **Be Respectful**: Treat all community members with respect
- **Be Helpful**: Help others when you can
- **Be Patient**: Remember that everyone is learning
- **Stay On Topic**: Keep discussions relevant to the project

## 📄 License & Legal

### MIT License
```
MIT License

Copyright (c) 2025 Sauce Labs Demo App Test Automation

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

### Third-Party Libraries
This project uses the following open-source libraries:
- **pytest**: Testing framework
- **Appium Python Client**: Mobile automation
- **Selenium**: Web driver protocol
- **Allure**: Test reporting
- **Requests**: HTTP library

### Disclaimer
This project is for educational and testing purposes. The Sauce Labs Demo App is used as a testing target with permission. Please ensure you have appropriate permissions before testing any mobile application.

---

**Created with ❤️ for the mobile testing community**

*Last Updated: September 15, 2025*
