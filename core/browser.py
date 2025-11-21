from playwright.sync_api import sync_playwright
import time
from config import URL, VIEWPORT


class BrowserController:
    def __init__(self):
        self.playwright = None
        self.browser = None
        self.page = None

    # ---------------------------------------------
    # Start browser
    # ---------------------------------------------
    def start(self, headless=False):
        self.playwright = sync_playwright().start()
        self.browser = self.playwright.chromium.launch(headless=headless)
        self.page = self.browser.new_page(viewport=VIEWPORT)
        return self.page

    # ---------------------------------------------
    # Stop browser
    # ---------------------------------------------
    def stop(self):
        try:
            self.browser.close()
        except:
            pass
        self.playwright.stop()

    # ---------------------------------------------
    # Open PowerBI dashboard
    # ---------------------------------------------
    def open_dashboard(self):
        print("[*] Loading PowerBI…")
        self.page.goto(URL, wait_until="networkidle")
        self.page.wait_for_timeout(3000)

        # click large tile
        size = self.page.viewport_size
        cx = int(size["width"] * 0.62)
        cy = int(size["height"] * 0.40)
        print("[*] Clicking dashboard tile…")
        self.page.mouse.click(cx, cy)
        self.page.wait_for_timeout(4000)
        print("[✓] Dashboard opened")

    # ---------------------------------------------
    # Select year 2025 in date filter
    # ---------------------------------------------
    def apply_year_filter(self):
        print("[*] Selecting year 2025…")
        self.page.locator('div.slicer-dropdown-menu[aria-label="Рік, Квартал, Місяць"]').click()
        self.page.wait_for_timeout(600)
        self.page.locator('div.slicerItemContainer span.slicerText', has_text="2025").click()
        print("[✓] Year filter applied")

    # ---------------------------------------------
    # Full restart: close → open → click tile → apply year filter
    # ---------------------------------------------
    def restart_page(self):
        print("[⚠] Restarting browser tab…")

        self.page.close()
        self.page = self.browser.new_page(viewport=VIEWPORT)

        self.open_dashboard()
        self.apply_year_filter()

        print("[✓] Restart complete")
        return self.page
