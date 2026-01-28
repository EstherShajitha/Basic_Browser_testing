from appium import webdriver
from appium.webdriver.common.appiumby import AppiumBy
from appium.options.ios import XCUITestOptions
import time

# --- Setup ---
options = XCUITestOptions()
options.platform_name = "iOS"
options.device_name = "iPhone 15"
options.platform_version = "17.5"
options.automation_name = "XCUITest"

options.bundle_id = "org.santa.ios.browser-dev"
options.use_new_wda = False
options.wda_local_port = 8100
options.no_reset = True

print("Launching Santa Browser...")

driver = webdriver.Remote(
    command_executor="http://127.0.0.1:4723",
    options=options
)

time.sleep(5)  # Wait for app to fully launch
print("App launched successfully")

try:
    # --- Wait for NTP to appear ---
    ntp = driver.find_element(AppiumBy.ACCESSIBILITY_ID, "NTP_Container")  # Replace with actual ID
    print("New Tab Page loaded")

    # --- Scroll to Quick Links section ---
    quick_links_section = driver.find_element(AppiumBy.ACCESSIBILITY_ID, "QuickLinksSection")  # Replace with actual ID
    driver.execute_script("mobile: scroll", {"element": quick_links_section.id, "toVisible": True})
    print("Scrolled to Quick Links")

    # --- Click the first quick link ---
    first_link = driver.find_element(AppiumBy.IOS_CLASS_CHAIN, "**/XCUIElementTypeButton[`name == 'QuickLink'`][1]")  # Adjust selector if needed
    link_name = first_link.get_attribute("name")
    first_link.click()
    print(f"Clicked Quick Link: {link_name}")

    # --- Wait for redirection ---
    time.sleep(5)

    # --- Verify redirection ---
    # If it's a webview, you can check current URL
    webviews = driver.find_elements(AppiumBy.CLASS_NAME, "XCUIElementTypeWebView")
    if webviews:
        driver.switch_to.context("WEBVIEW_1")
        current_url = driver.execute_script("return window.location.href;")
        print(f"Redirected URL: {current_url}")
        if "expected-domain.com" in current_url:
            print("Quick link redirection successful ✅")
        else:
            print("Quick link redirection failed ❌")
        driver.switch_to.context("NATIVE_APP")
    else:
        print("No webview found; redirection verification skipped")

except Exception as e:
    print(f"Test failed: {e}")

finally:
    driver.quit()
    print("Driver session ended")
