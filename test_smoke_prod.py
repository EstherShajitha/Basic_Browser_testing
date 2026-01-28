from appium import webdriver
from appium.options.ios import XCUITestOptions
import time

options = XCUITestOptions()
options.platform_name = "iOS"
options.device_name = "user'siPhone"
options.platform_version = "18.6.2"
options.automation_name = "XCUITest"
options.udid="00008101-001D0C4E2200801E"
options.bundle_id = "org.santa.ios.browser"
options.use_new_wda = False
options.wda_local_port = 8100
options.no_reset = True

print("Launching Santa Browser...")

driver = webdriver.Remote(
    command_executor="http://127.0.0.1:4723",
    options=options
)


time.sleep(5)

print("App launched successfully")

driver.quit()
