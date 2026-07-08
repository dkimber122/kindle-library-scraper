# Kindle Library Scraper

A Python + Playwright utility that logs into your Amazon account, navigates to your **Your Books** page, loads your entire Kindle library, and exports your Kindle ASINs and book titles to TXT and CSV files.

This project uses browser automation and **does not** rely on Amazon's private APIs.

---

## Features

- Exports Kindle ASINs and book titles
- Automatically clicks **Load more titles**
- Removes duplicate titles
- Saves the results to `books.txt` and `books.csv`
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

The exported files will be saved as:

```
books.txt
books.csv
```

---

## First Run

On the first run, the browser will open so you can sign in to your Amazon account. Your login session is saved in the Playwright profile directory. Future runs will reuse this session unless Amazon requires you to sign in again.

## Notes

- This project is intended to export **your own** Kindle library.
- It relies on the current Amazon website layout.
- If Amazon changes the page structure, the scraper may need to be updated.

---

## Future Plans

- Speed up processing
- Export authors
- Export cover URLs
- JSON export
- Command-line arguments (`--csv`, `--json`, `--headless`)

---

## Example Output

### Terminal

```text
Finished!

Final total: 1249 books
Books missing ASIN: 35
```
---

### books.txt

```text
B0FMR3YRFD 1906 San Francisco Earthquake: A History from Beginning to End
B00LRWK2W6 1965: The Most Revolutionary Year in Music
B0H6T93Z4S 1984
B002L6I06M 2045: A Story of Our Future
```
---

### books.csv

```text
NO_ASIN,101 Labs - Wireshark WCNA
B015LLTU26,11 out of 10: A Collection of Humorous Medical Short Stories
B0FPGNZR35,115 World Biographies: Famous Figures Who Shaped Human History Vol. 1
B072HHLTRK,120 Short Stories (Annotated): A Short Stories Collection
```

## Recent Changes

- Added ASIN data
- Added CSV export

## License

MIT License

