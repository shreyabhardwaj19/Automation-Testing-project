from playwright.sync_api import sync_playwright
import time

def example_1_launch_browser():
    print("Example 1: Launch a single browser")

    with sync_playwright() as p:
        # Launch browser in visible mode
        browser = p.chromium.launch(headless=False)

        # Create a new browser context (like incognito)
        context = browser.new_context()

        # Create a new page
        page = context.new_page()

        # Navigate to a website
        page.goto("https://www.google.com")

        # Wait for 3 seconds so you can see the browser
        time.sleep(3)

        # Close the browser
        browser.close()

example_1_launch_browser()