from appium import webdriver
from appium.options.ios import XCUITestOptions
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# ------------------ CAPABILITIES ------------------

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
wait = WebDriverWait(driver, 30)

try:
    print("⏳ Waiting for Santa Browser to stabilize...")
    time.sleep(5)

    # ------------------------------------------------
    # STEP 1️⃣ Open Tab Grid
    # ------------------------------------------------
    tab_grid_button = wait.until(
        EC.presence_of_element_located(
            (AppiumBy.ACCESSIBILITY_ID, "TabGridDoneButtonIdentifier")
        )
    )
    tab_grid_button.click()
    print("✅ Tab Grid opened")

    time.sleep(2)

    # STEP 2️⃣ Open Settings (Gear Icon) — FIXED
    settings_gear = wait.until(
    EC.element_to_be_clickable(
        (AppiumBy.ACCESSIBILITY_ID, "kToolsMenuSettingsId-promoBadge")
    )
    )
    settings_gear.click()
    print("⚙️ Settings gear clicked")

    # ------------------------------------------------
    # STEP 3️⃣ Open Default Browser
    # ------------------------------------------------
    default_browser = wait.until(
        EC.presence_of_element_located(
            (AppiumBy.IOS_PREDICATE, "label == 'Default browser'")
        )
    )
    default_browser.click()
    print("🌐 Default Browser screen opened")

    time.sleep(2)

    print("🎉 Scenario completed successfully")

except Exception as e:
    print(f"❌ Test failed: {e}")

finally:
    driver.quit()
    print("🛑 Driver session ended")
