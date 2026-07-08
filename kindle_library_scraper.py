from playwright.sync_api import sync_playwright
import csv

missing_asin_count = 0

PROFILE = r"C:\PlaywrightProfiles\Amazon"

def save_titles(books):
    """Write book titles to text file."""
    with open("books.txt", "w", encoding="utf-8") as f:
        for asin, title in sorted(books, key=lambda x: x[1].lower()):
            f.write(f"{asin} {title}\n")

def save_csv(books):
    with open("books.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)

        # Header row
        writer.writerow(["ASIN", "Title"])

        # Data rows
        for asin, title in sorted(books, key=lambda x: x[1].lower()):
            writer.writerow([asin, title])

def collect_visible_books(page, books):
    """Collect all currently visible books from the page."""

    global missing_asin_count

    book_cards = page.locator('[data-testid="book-cover-image-link"]')

    for i in range(book_cards.count()):
        book = book_cards.nth(i)

        title = book.locator("img").get_attribute("alt")

        asin_locator = book.locator('[data-csa-c-content-id]')

        if asin_locator.count() > 0:
            asin = asin_locator.first.get_attribute("data-csa-c-content-id")
            asin = asin.removeprefix("asin:").rstrip(";")
        else:
            asin = "NO_ASIN"

        if title:
            book_entry = (asin, title)

            if book_entry not in books:
                if asin == "NO_ASIN":
                    missing_asin_count += 1

                books.add(book_entry) 

def click_load_more(page):
    """Load more book titles."""
    load_more = page.get_by_role("button", name="Load more titles")

    print("Buttons:", load_more.count())

    if load_more.count() == 0:
        return False

    print("Clicking Load more...")
    load_more.click()
    page.wait_for_timeout(5000)

    return True

def main():
    
    with sync_playwright() as p:

        context = p.chromium.launch_persistent_context(
            user_data_dir=PROFILE,
            channel="chrome",
            headless=False,
        )

        page = context.new_page()

        # Load Amazon book library.
        # May require an Amazon login on first run.
        page.goto(
            "https://www.amazon.com/your-books?tabView=library",
            wait_until="domcontentloaded"
        )

        page.wait_for_timeout(5000)
        books = set()
        click_count = 0

        while True:

            collect_visible_books(page, books)

            print(f"After click {click_count}: {len(books)} unique books")

            if not click_load_more(page):
                print("Finished!")
                break

            click_count += 1

        print(f"\nFinal total: {len(books)} books")
        print(f"Books missing ASIN: {missing_asin_count}")

        save_titles(books)
        save_csv(books)

        context.close()

if __name__ == "__main__":
    main()
