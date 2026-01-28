from appium import webdriver
from appium.webdriver.common.appiumby import AppiumBy
from appium.options.ios import XCUITestOptions
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# ---------- OPTIONS ----------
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

# ---------- DRIVER ----------
driver = webdriver.Remote(
    command_executor="http://127.0.0.1:4723",
    options=options
)

wait = WebDriverWait(driver, 25)

def tap_by_coordinates(element):
    rect = element.rect
    x = rect["x"] + rect["width"] / 2
    y = rect["y"] + rect["height"] / 2
    driver.execute_script("mobile: tap", {"x": x, "y": y})

try:
    print("⏳ Waiting for Santa Browser to stabilize...")
    time.sleep(5)

    # ---------- STEP 1: OPEN TAB GRID ----------
    tab_grid_btn = wait.until(
        EC.presence_of_element_located(
            (AppiumBy.ACCESSIBILITY_ID, "TabGridDoneButtonIdentifier")
        )
    )
    tab_grid_btn.click()
    print("✅ Tab Grid opened")

    # ---------- STEP 2: WAIT FOR TOOLS POPUP ----------
    tools_menu = wait.until(
        EC.presence_of_element_located(
            (AppiumBy.ACCESSIBILITY_ID, "kPopupMenuToolsMenuTableViewId")
        )
    )
    print("📜 Tools popup visible")

    # ---------- STEP 3: FIND & CLICK SETTINGS ----------
    settings_opened = False

    for attempt in range(6):
        try:
            settings_btn = driver.find_element(
                AppiumBy.ACCESSIBILITY_ID,
                "kToolsMenuSettingsId"
            )

            hittable = settings_btn.get_attribute("hittable")
            print(f"🔍 Settings hittable: {hittable}")

            if hittable == "true":
                tap_by_coordinates(settings_btn)
            else:
                tap_by_coordinates(settings_btn)

            # ---------- STEP 4: VERIFY SETTINGS SCREEN ----------
            wait.until(
                EC.presence_of_element_located(
                    (AppiumBy.ACCESSIBILITY_ID, "Default browser")
                )
            )

            print("⚙️ Settings opened successfully")
            settings_opened = True
            break

        except:
            print(f"🔁 Settings not visible, swiping menu (attempt {attempt + 1})")

            driver.execute_script("mobile: swipe", {
                "direction": "left"
            })
            time.sleep(1)

    if not settings_opened:
        raise Exception("Settings screen did NOT open after retries")

    # ---------- STEP 5: DEFAULT BROWSER SCREEN ----------
    print("🌐 Default Browser screen visible")
    print("🎉 Scenario completed successfully")

except Exception as e:
    print(f"❌ Test failed: {e}")

finally:
    driver.quit()
    print("🛑 Driver session ended")
