import time

# ================================================================
# Open "Назва курсу" slicer
# ================================================================
def open_filter(page):
    print("[*] Opening Course Name filter…")

    btn = page.locator('div.slicer-dropdown-menu[aria-label="fullname"]')
    btn.click()
    page.wait_for_timeout(150)

    if not wait_until_filter_open(page):
        print("[!] First attempt failed — retrying…")
        btn.click()
        page.wait_for_timeout(200)

    if not wait_until_filter_open(page):
        print("[!!!] Filter did NOT open — aborting step.")
    else:
        print("[✓] Filter opened")



# ================================================================
# Scroll filter list
# ================================================================
def scroll_filter(page, amount=20):
    """Scroll inside the slicer list."""
    try:
        box = page.locator("div.slicer-dropdown-popup .scrollbar-inner").first.bounding_box()
        page.mouse.move(box["x"] + box["width"] / 2, box["y"] + box["height"] / 2)
        page.mouse.wheel(0, amount)
        page.wait_for_timeout(200)
    except:
        print("[!] Filter scroll failed")


# ================================================================
# Find specific row-index in slicer
# ================================================================
def find_row_index(page, index: int):
    locator = page.locator(f'div.slicer-dropdown-popup [data-row-index="{index}"]')
    return locator if locator.count() > 0 else None


# ================================================================
# Deep scroll search
# ================================================================
def find_row_with_scrolling(page, index, max_passes=5, scrolls_per_pass=30):
    """Improved scroll logic: attempts multiple passes down and up to find the element."""
    print(f"[*] Searching row-index {index} with improved deep scrolling")

    for pass_num in range(max_passes):
        for direction in [1, -1]:  # down then up
            for i in range(scrolls_per_pass):
                el = find_row_index(page, index)
                if el:
                    print(f"[✓] Found row-index {index} after pass {pass_num + 1}, scroll {i + 1}, direction {'down' if direction == 1 else 'up'}")
                    return el
                scroll_filter(page, amount=150 * direction)
                page.wait_for_timeout(200)

    print(f"[!] Could not find row-index {index} after {max_passes} passes")
    return None




# ================================================================
# Click row
# ================================================================
def click_row(page, locator, index: int):
    print(f"[✓] Selecting row-index {index}")
    try:
        locator.first.wait_for(state="visible", timeout=3000)
        locator.first.wait_for(state="attached", timeout=3000)
        page.wait_for_timeout(300)
        locator.first.click()
        page.wait_for_timeout(600)
    except Exception as e:
        print(f"[!] Failed to click row {index}: {str(e)}")



# ================================================================
# Disable previously selected row
# ================================================================
def disable_row_index(page, index):
    """Disable category by clicking it again (toggle off)."""
    print(f"[*] Trying to disable previous category {index}")

    el = find_row_with_scrolling(page, index)
    if not el:
        print(f"[!] Cannot disable — row {index} not found")
        return False

    try:
        el.first.click()      # обычный клик = выключение
        page.wait_for_timeout(400)
        print(f"[✓] Category {index} disabled")
        return True
    except Exception as e:
        print(f"[!] Failed to disable category: {e}")
        return False

def wait_until_filter_open(page, timeout=3000):
    """Wait until slicer dropdown is actually open and visible."""
    for _ in range(timeout // 50):
        popup = page.locator("div.slicer-dropdown-popup")
        if popup.count() > 0:
            box = popup.first.bounding_box()
            if box and box["height"] > 50:
                return True
        page.wait_for_timeout(50)
    return False
