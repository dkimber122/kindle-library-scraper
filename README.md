Kindle Library Scraper is a Python + Playwright utility that logs into your Amazon account, navigates to the Your Books page, loads your entire Kindle library, and exports your book titles to a text file. It uses browser automation and does not rely on Amazon's private APIs.

# Kindle Library Scraper

A Python + Playwright utility that logs into your Amazon account, navigates to your **Your Books** page, loads your entire Kindle library, and exports your book titles to a text file.

This project uses browser automation and **does not** rely on Amazon's private APIs.

---

## Features

- Exports ASINs and your Kindle book titles
- Automatically clicks **Load more titles**
- Removes duplicate titles
- Saves the results to `books.txt`
- Built with Playwright

---

## Requirements

- Python 3.12 or newer
- Google Chrome or Microsoft Edge

---

## Installation

```bash
git clone https://github.com/dkimber122/kindle-library-scraper.git
cd kindle-library-scraper

python -m venv .venv

# Windows
.venv\Scripts\activate

pip install -r requirements.txt
playwright install
```

---

## Usage

```bash
python kindle_library_scraper.py
```

The exported list will be saved as:

```
books.txt
```

---

## Notes

- This project is intended to export **your own** Kindle library.
- It relies on the current Amazon website layout.
- If Amazon changes the page structure, the scraper may need to be updated.

---

## Future Plans

- CSV export
- JSON export
- Export authors
- Export cover URLs
- Command-line arguments (`--csv`, `--json`, `--headless`)

---

## Example Output

### Terminal

```text
After click 13: 1246 unique books
Buttons: 0
Finished!

Final total: 1246 books
```
---

### books.txt

```text
asin:B00LRWK2W6; 1965: The Most Revolutionary Year in Music
asin:B0H6T93Z4S; 1984
asin:B002L6I06M; 2045: A Story of Our Future
```
---

## Changes

- fixed click_count typo
- added ASIN to output

## License

MIT License

