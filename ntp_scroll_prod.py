#!/usr/bin/env python3
# ntp_scroll_test.py

from appium import webdriver
import time
from appium.options.ios import XCUITestOptions
# --------------------------
# 1️⃣ Desired capabilities as a dict
# --------------------------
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
# --------------------------
# 2️⃣ Connect to Appium server
# --------------------------
driver = webdriver.Remote(
    command_executor="http://127.0.0.1:4723",
    options=options
)

print("✅ App launched successfully")
time.sleep(5)  # wait for NTP to load

# --------------------------
# 3️⃣ Swipe up on NTP
# --------------------------
try:
    driver.execute_script(
        "mobile: swipe",
        {
            "direction": "up",   # required
            "velocity": 1000     # optional
        }
    )
    print("✅ Swiped up successfully on NTP")

except Exception as e:
    print(f"❌ Error during swipe: {e}")

# --------------------------
# 4️⃣ Quit driver
# --------------------------
driver.quit()
print("🛑 Test finished")
