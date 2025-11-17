from playwright.sync_api import sync_playwright
import time

def example_2_launch_multiple_browsers():
    """Example 2: Launch multiple browsers simultaneously"""

    with sync_playwright() as p:

        # Launch first browser - Chromium
        browser1 = p.chromium.launch(headless=False)
        context1 = browser1.new_context()
        page1 = context1.new_page()
        page1.goto("https://www.google.com")

        # Launch second browser - Firefox
        browser2 = p.firefox.launch(headless=False)
        context2 = browser2.new_context()
        page2 = context2.new_page()
        page2.goto("https://www.github.com")

        # Launch third browser - WebKit (Safari engine)
        browser3 = p.webkit.launch(headless=False)
        context3 = browser3.new_context()
        page3 = context3.new_page()
        page3.goto("https://stackoverflow.com")

        # Wait for 5 seconds to see all browsers
        time.sleep(5)

        # Close all browsers
        browser1.close()
        browser2.close()
        browser3.close()


example_2_launch_multiple_browsers()