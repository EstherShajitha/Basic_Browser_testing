import subprocess

def launch_app(bundle_id):
    """Launch app on booted simulator"""
    result = subprocess.run(
        ["xcrun", "simctl", "launch", "booted", bundle_id],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )
    return result.stdout, result.stderr

def screenshot_app(filename="/tmp/screenshot.png"):
    """Take screenshot of simulator"""
    result = subprocess.run(
        ["xcrun", "simctl", "io", "booted", "screenshot", filename],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )
    return filename, result.stderr

def terminate_app(bundle_id):
    """Terminate app on simulator"""
    subprocess.run(["xcrun", "simctl", "terminate", "booted", bundle_id])


