import os
from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.options.ios import XCUITestOptions
from config.config import Config

class DriverFactory:
    @staticmethod
    def get_driver(platform):
        if platform.lower() == 'android':
            caps = Config.ANDROID_CAPS.copy()
            if os.getenv("ANDROID_APP_ID"):
                caps["app"] = os.getenv("ANDROID_APP_ID")
            options = UiAutomator2Options().load_capabilities(caps)
        elif platform.lower() == 'ios':
            caps = Config.IOS_CAPS.copy()
            if os.getenv("IOS_APP_ID"):
                caps["app"] = os.getenv("IOS_APP_ID")
            options = XCUITestOptions().load_capabilities(caps)
        else:
            raise Exception("Unsupported platform: %s" % platform)

        if Config.USE_BROWSERSTACK:
            username = os.getenv('BROWSERSTACK_USERNAME')
            access_key = os.getenv('BROWSERSTACK_ACCESS_KEY')
            remote_url = f"https://{username}:{access_key}@hub-cloud.browserstack.com"
        else:
            remote_url = "http://localhost:4723"

        driver = webdriver.Remote(command_executor=remote_url, options=options)
        return driver

    @staticmethod
    def quit_driver(driver):
        if driver:
            driver.quit()