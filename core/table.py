# ================================================================
# Table interactions (scroll + activation)
# ================================================================
import csv

def save_rows(rows, filename="result.csv"):
    with open(filename, "a", encoding="utf-8", newline="") as f:
        writer = csv.writer(f, delimiter=';')
        for row in rows:
            writer.writerow(row)

    print(f"[✓] Saved {len(rows)} rows")


def scroll_page_down(page, amount=300, pause=10):
    """Scroll table down — standard wheel scrolling."""
    size = page.viewport_size
    cx = size["width"] // 2
    cy = size["height"] // 2

    page.mouse.move(cx, cy)
    page.mouse.click(cx, cy)
    page.mouse.wheel(0, amount)
    page.wait_for_timeout(pause)


# ================================================================
# Table parsing
# ================================================================
def parse_full_table(page):
    print("[*] Parsing table…")

    seen = set()
    collected = []
    iteration = 0

    while True:
        iteration += 1

        rows = page.locator('div[role="presentation"].scrollable-cells-container').all()
        new_count = 0

        for r in rows:
            cells = r.locator('div[role="gridcell"]').all()
            raw = [c.inner_text().strip() for c in cells]

            # remove technical PowerBI “Select row” column
            if raw and raw[0].lower().startswith("выбрать строку"):
                raw = raw[1:]

            if len(raw) == 1 and raw[0].lower().startswith("выбрать строку"):
                continue

            row = tuple(raw)
            if not row:
                continue

            if row in seen:
                continue

            seen.add(row)
            collected.append(row)
            new_count += 1

        # log each 100 iterations
        if iteration % 100 == 0:
            print(f"[→] Iteration {iteration}, total rows: {len(collected)}")

        # stop when no new data appears
        if new_count == 0:
            print("[✓] Table parsing completed")
            break

        scroll_page_down(page)

    return collected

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

