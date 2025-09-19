import os

class Config:
    USE_BROWSERSTACK = bool(os.getenv("BROWSERSTACK_USERNAME"))
    IMPLICIT_WAIT = int(os.getenv("IMPLICIT_WAIT", 10))
    EXPLICIT_WAIT = int(os.getenv("EXPLICIT_WAIT", 20))

    ANDROID_CAPS = {
        "platformName": "Android",
        "deviceName": "Android Phone",
        "platformVersion": "11.0",
        "app": os.getenv("ANDROID_APP_ID", "bs://3818fade86a569e4b80e84d444b5f53348098d04"),
        "automationName": "UiAutomator2",
        "browserstack.debug": True,
        "browserstack.appiumLogs": True,
        "browserstack.networkLogs": True,
        "project": "Sauce Labs Demo App Tests",
        "build": "Python Appium Tests",
        "name": "Android Test"
    }

    IOS_CAPS = {
        "platformName": "iOS",
        "deviceName": "iPhone 14",
        "platformVersion": "16",
        "app": os.getenv("IOS_APP_ID", ""),  # Provide your iOS app id
        "automationName": "XCUITest",
        "browserstack.debug": True,
        "browserstack.appiumLogs": True,
        "browserstack.networkLogs": True,
        "project": "Sauce Labs Demo App Tests",
        "build": "Python Appium Tests",
        "name": "iOS Test"
    }