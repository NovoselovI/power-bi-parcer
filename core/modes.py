from core.filter import (
    open_filter,
    click_row,
    find_row_with_scrolling,
    disable_row_index,
    scroll_filter
)

from core.table import (
    click_table_area,
    parse_full_table,
    save_rows
)


# ====================================================================
# MODE 1 — parse selected categories
# ====================================================================
def run_mode_selected(page, category_list):

    print("\n=== MODE 1: Selected categories ===")

    prev = None

    for idx in category_list:
        print(f"\n[→] Parsing category {idx}")

        open_filter(page)

        if prev is not None:
            disable_row_index(page, prev)

        el = find_row_with_scrolling(page, idx)
        if not el:
            print(f"[!] Category {idx} not found — skipping")
            continue

        click_row(page, el, idx)

        page.wait_for_timeout(1200)

        from core.navigation import click_focus_button, click_back_to_report
        if not click_focus_button(page):
            print("[!] Focus button not found — skipping")
            continue

        click_table_area(page)

        rows = parse_full_table(page)
        save_rows(rows, filename="selected_categories.csv")

        click_back_to_report(page)

        prev = idx
        page.wait_for_timeout(500)

    print("\n[✓] Mode 1 finished\n")



# ====================================================================
# MODE 2 — full auto mode (FIXED)
# ====================================================================
def run_mode_all(page, browser):

    print("\n=== MODE 2: Parse ALL categories ===")

    open_filter(page)

    current_idx = 1
    prev_idx = None
    misses = 0
    MAX_MISSES = 25
    cycle_count = 0
    just_restarted = False

    while True:

        print(f"\n[→] Searching row-index {current_idx}")


        open_filter(page)


        if prev_idx is not None and not just_restarted:
            disable_row_index(page, prev_idx)


        if just_restarted:
            just_restarted = False


        el = find_row_with_scrolling(page, current_idx)
        if not el:
            scroll_filter(page)
            misses += 1

            if misses >= MAX_MISSES:
                print("\n[✓] No more categories.\n")
                break

            continue

        click_row(page, el, current_idx)
        prev_idx = current_idx

        from core.navigation import click_focus_button, click_back_to_report
        click_focus_button(page)
        click_table_area(page)

        rows = parse_full_table(page)
        save_rows(rows, filename="all_categories.csv")

        click_back_to_report(page)

        cycle_count += 1


        if cycle_count >= 3:
            print("[i] Restarting page...")
            page = browser.restart_page()


            page.wait_for_timeout(2000)


            size = page.viewport_size
            page.mouse.click(size["width"] // 2, size["height"] // 2)
            page.wait_for_timeout(800)

            open_filter(page)

            cycle_count = 0
            just_restarted = True
        else:
            open_filter(page)

        scroll_filter(page)
        current_idx += 1



# ====================================================================
# MODE selecting
# ====================================================================
def run_mode(page, browser):
    print("\nChoose mode:")
    print("1 — Parse selected categories")
    print("2 — Parse ALL categories")

    mode = input("Enter mode number: ").strip()

    if mode == "1":
        raw = input("Enter categories like 5,8,12: ")
        selected = [int(x.strip()) for x in raw.split(",") if x.strip().isdigit()]
        run_mode_selected(page, selected)

    elif mode == "2":
        run_mode_all(page, browser)

    else:
        print("[!] Unknown mode")
