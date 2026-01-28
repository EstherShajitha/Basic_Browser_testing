from appium import webdriver
from appium.webdriver.common.appiumby import AppiumBy
from appium.options.ios import XCUITestOptions
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# ---------- Capabilities ----------
options = XCUITestOptions()
options.platform_name = "iOS"
options.device_name = "iPhone 15"
options.platform_version = "17.5"
options.automation_name = "XCUITest"

options.bundle_id = "org.santa.ios.browser-dev"
options.no_reset = True
options.use_new_wda = False
options.wda_local_port = 8100

driver = webdriver.Remote("http://127.0.0.1:4723", options=options)
wait = WebDriverWait(driver, 25)

try:
    # STEP 1: Wait for Cashback button on NTP
    cashback_button = wait.until(
        EC.presence_of_element_located(
            (AppiumBy.ACCESSIBILITY_ID, "Cashback")
        )
    )
    cashback_button.click()
    print("Clicked Cashback button 💰")

    # STEP 2: Wait for Back button (Cashback page loaded)
    back_button = wait.until(
        EC.presence_of_element_located(
            (AppiumBy.ACCESSIBILITY_ID, "Back")
        )
    )
    print("Cashback redirection successful ✅")

    # STEP 3: Click Back
    back_button.click()
    print("Clicked Back button 🔙")

    # STEP 4: Verify return to NTP
    wait.until(
        EC.presence_of_element_located(
            (AppiumBy.ACCESSIBILITY_ID, "Search or type URL")
        )
    )
    print("Returned to NTP successfully ✅")

except Exception as e:
    print(f"Test failed: {e}")

finally:
    driver.quit()
    print("Driver session ended")
