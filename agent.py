
import time
from playwright.sync_api import sync_playwright

URL = "https://exam.sanand.workers.dev/tds-2026-09-ga6#hq-night-chart-server"

def main():

    with sync_playwright() as p:

        browser = p.chromium.launch_persistent_context(
            user_data_dir="browser-profile",
            headless=False
        )

        page = browser.pages[0] if browser.pages else browser.new_page()

        print("Opening GA6...")
        page.goto(URL, wait_until="domcontentloaded")

        print("\nPlease sign in to GA6 in the browser.")
        input("After signing in and seeing your questions, press ENTER here...")

        print("Checking login...")

        while True:

            page.reload(wait_until="domcontentloaded")
            page.wait_for_timeout(2000)

            text = page.locator("body").inner_text()

            if "Sign in with Google" not in text:
                print("Login successful!")
                break

            print("Still waiting for login...")
            input("Sign in in the browser, then press ENTER...")

        print("\nMonitoring for the chart...")

        while True:

            page.reload(wait_until="domcontentloaded")
            page.wait_for_timeout(2000)

            text = page.locator("body").inner_text()

            if "No chart currently available" in text:
                print("Chart unavailable. Next check in 30 seconds.")
                time.sleep(30)
                continue

            link = page.get_by_role("link", name="Open your chart")

            if link.count() > 0:
                print("CHART FOUND!")
                link.click()
                break

            print("Chart not detected. Retrying in 30 seconds.")
            time.sleep(30)

        input("Chart opened. Press ENTER to close.")
        browser.close()


if __name__ == "__main__":
    main()
