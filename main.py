from core.browser import BrowserController
from core.modes import run_mode

def main():
    browser = BrowserController()
    page = browser.start(headless=False)

    browser.open_dashboard()
    browser.apply_year_filter()

    run_mode(page, browser)   # <-- режимы парсинга

    browser.stop()


if __name__ == "__main__":
    main()
