from appium import webdriver
from appium.webdriver.common.appiumby import AppiumBy
from appium.options.ios import XCUITestOptions
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# ---------- Capabilities ----------
options = XCUITestOptions()
options.platform_name = "iOS"
options.device_name = "iPhone 15"
options.platform_version = "17.5"
options.automation_name = "XCUITest"
options.bundle_id = "org.santa.ios.browser-dev"
options.no_reset = True

driver = webdriver.Remote("http://127.0.0.1:4723", options=options)
wait = WebDriverWait(driver, 40)

try:
    # STEP 1: Wait for NTP container
    wait.until(
        EC.presence_of_element_located(
            (AppiumBy.ACCESSIBILITY_ID, "Welcome to Santa")
        )
    )
    print("NTP loaded")

    # STEP 2: Wait a bit for ads to load
    time.sleep(5)

    # STEP 3: Fetch all banner ads
    banner_ads = driver.find_elements(
        AppiumBy.IOS_CLASS_CHAIN,
        '**/XCUIElementTypeLink'
    )

    print(f"Banner ads found: {len(banner_ads)}")

    if len(banner_ads) == 0:
        raise Exception("No banner ads loaded")

    # STEP 4: Click first available banner
    banner_ads[0].click()
    print("Clicked banner ad")

    # STEP 5: Wait for navigation
    time.sleep(5)

    # STEP 6: Switch to WEBVIEW if available
    contexts = driver.contexts
    print("Contexts:", contexts)

    for ctx in contexts:
        if "WEBVIEW" in ctx:
            driver.switch_to.context(ctx)
            print("Switched to WEBVIEW")
            print("Redirected URL:", driver.current_url)
            break
    else:
        print("No WEBVIEW detected (may be native redirect)")

    # STEP 7: Return to native
    driver.switch_to.context("NATIVE_APP")

    # STEP 8: Back to NTP
    back_btn = wait.until(
        EC.presence_of_element_located(
            (AppiumBy.ACCESSIBILITY_ID, "Back")
        )
    )
    back_btn.click()
    print("Returned to NTP")

except Exception as e:
    print(f"Test failed: {e}")

finally:
    driver.quit()
    print("Driver session ended")
