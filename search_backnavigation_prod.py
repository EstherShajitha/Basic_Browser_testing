from appium import webdriver
from appium.webdriver.common.appiumby import AppiumBy
from appium.options.ios import XCUITestOptions
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

options = XCUITestOptions()
options.platform_name = "iOS"
options.automation_name = "XCUITest"
options.device_name = "user’s iPhone"
options.platform_version = "18.6.2"
options.udid = "00008101-001D0C4E2200801E"
options.bundle_id = "org.santa.ios.browser"
options.no_reset = True
options.use_new_wda = False
options.new_command_timeout = 300

driver = webdriver.Remote("http://127.0.0.1:4723", options=options)
wait = WebDriverWait(driver, 40)

try:
    print("⏳ Waiting for app to stabilize...")
    time.sleep(8)

    # STEP 1: Tap search bar (Fake Omnibox)
    search_bar = wait.until(
        EC.element_to_be_clickable(
            (AppiumBy.ACCESSIBILITY_ID, "NTPHomeFakeOmniboxAccessibilityID")
        )
    )
    search_bar.click()
    print("✅ Search bar tapped")

    # STEP 2: Wait for TextField
    search_field = wait.until(
        EC.presence_of_element_located(
            (AppiumBy.IOS_CLASS_CHAIN, "**/XCUIElementTypeTextField")
        )
    )

    # STEP 3: Type search query
    search_field.send_keys("https://rewards.santabrowser.com")
    time.sleep(1)

    # ✅ STEP 4: Press ENTER (REAL DEVICE SAFE)
    search_field.send_keys("\n")
    print("✅ Search submitted")

    # STEP 5: Wait for Back button
    back_button = wait.until(
        EC.presence_of_element_located(
            (AppiumBy.ACCESSIBILITY_ID, "Back")
        )
    )
    print("✅ Page loaded")

    # STEP 6: Tap Back
    back_button.click()
    print("🔙 Back clicked")

    # STEP 7: Verify NTP
    wait.until(
        EC.presence_of_element_located(
            (AppiumBy.ACCESSIBILITY_ID, "NTPHomeFakeOmniboxAccessibilityID")
        )
    )
    print("✅ Returned to NTP")

except Exception as e:
    print(f"❌ Test failed: {e}")

finally:
    driver.quit()
    print("🛑 Driver session ended")
