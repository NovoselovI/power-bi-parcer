# core/navigation.py

from config import URL

def open_dashboard(page):
    print("[*] Loading PowerBI…")
    page.goto(URL, wait_until="networkidle")
    page.wait_for_timeout(3000)

def click_main_tile(page):
    """Click big tile on the first page."""
    size = page.viewport_size
    cx = int(size["width"] * 0.62)
    cy = int(size["height"] * 0.40)
    page.mouse.click(cx, cy)
    print("[✓] Main tile clicked")
    page.wait_for_timeout(4000)

def select_year_2025(page):
    """Open year slicer and select 2025."""
    print("[*] Selecting year 2025…")
    page.locator('div.slicer-dropdown-menu[aria-label="Рік, Квартал, Місяць"]').click()
    page.wait_for_timeout(600)
    page.locator(
        'div.slicerItemContainer span.slicerText',
        has_text="2025"
    ).click()
    page.wait_for_timeout(700)
    print("[✓] Year 2025 applied")

def click_focus_button(page):
    size = page.viewport_size
    page.mouse.move(size["width"] // 2, size["height"] // 2)
    page.wait_for_timeout(400)

    result = page.evaluate("""
        () => {
            const btn = document.querySelector('button[data-testid="focus-mode-btn"]');
            if (btn) { btn.click(); return true; }
            return false;
        }
    """)

    print("[✓] Focus mode" if result else "[!] Focus button not found")
    return result


def click_back_to_report(page):
    size = page.viewport_size
    page.mouse.move(size["width"] // 2, 50)
    page.wait_for_timeout(250)

    result = page.evaluate("""
        () => {
            const btn = document.querySelector('button[data-testid=\"back-to-report-button\"]');
            if (btn) { btn.click(); return true; }
            return false;
        }
    """)

    print("[✓] Back to report" if result else "[!] Back button missing")
    return result


def click_table_area(page):
    """Click inside the table once to close open menus."""
    try:
        table = page.locator('div.scrollable-cells-container').first
        box = table.bounding_box()
        if not box:
            print("[!] Table not found")
            return

        cx = box["x"] + box["width"] / 2
        cy = box["y"] + box["height"] / 2

        page.mouse.move(cx, cy)
        page.mouse.click(cx, cy)
        page.wait_for_timeout(250)

        print("[✓] Table activated")
    except Exception as e:
        print("[!] Error clicking table:", e)
