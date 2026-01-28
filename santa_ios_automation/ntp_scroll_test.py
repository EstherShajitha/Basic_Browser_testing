from appium import webdriver
from appium.options.ios import XCUITestOptions

options = XCUITestOptions()
options.platform_name = "iOS"
options.automation_name = "XCUITest"
options.device_name = "iPhone 15"   # match your simulator
options.platform_version = "17.5"   # match simulator OS
options.bundle_id = "org.santa.ios.browser-dev"

# 🔑 FIXES FOR WDA
options.set_capability("wdaLaunchTimeout", 120000)
options.set_capability("wdaStartupRetries", 3)
options.set_capability("wdaStartupRetryInterval", 20000)
options.set_capability("useNewWDA", True)
options.set_capability("showXcodeLog", True)

driver = webdriver.Remote("http://127.0.0.1:4723", options=options)


