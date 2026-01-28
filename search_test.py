from appium import webdriver
from appium.webdriver.common.appiumby import AppiumBy
from appium.options.ios import XCUITestOptions
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# ---------- Appium Capabilities ----------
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
wait = WebDriverWait(driver, 20)

try:
    # STEP 1: Tap on StaticText search placeholder
    search_placeholder = wait.until(
        EC.presence_of_element_located(
            (AppiumBy.ACCESSIBILITY_ID, "Search or type URL")
        )
    )
    search_placeholder.click()
    print("Tapped on search placeholder ✅")

    # STEP 2: Wait for actual TextField to appear
    search_field = wait.until(
        EC.presence_of_element_located(
            (AppiumBy.IOS_CLASS_CHAIN, "**/XCUIElementTypeTextField")
        )
    )
    print("Search TextField is active ✅")

    # STEP 3: Enter query
    query = "Santa Browser"
    search_field.send_keys(query)
    print(f"Entered query: {query}")

    # STEP 4: Submit search (Return key)
    search_field.send_keys("\n")
    print("Search submitted ✅")

    # STEP 5: Wait for results (replace later with validation)
    time.sleep(5)
    print("Search results loaded ✅")

except Exception as e:
    print(f"Test failed: {e}")

finally:
    driver.quit()
    print("Driver session ended")
