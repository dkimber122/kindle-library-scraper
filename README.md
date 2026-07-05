Kindle Library Scraper is a Python + Playwright utility that logs into your Amazon account, navigates to the Your Books page, loads your entire Kindle library, and exports your book titles to a text file. It uses browser automation and does not rely on Amazon's private APIs.

pip insta# Kindle Library Scraper

A Python + Playwright utility that logs into your Amazon account, navigates to your **Your Books** page, loads your entire Kindle library, and exports your book titles to a text file.

This project uses browser automation and **does not** rely on Amazon's private APIs.

---

## Features

- Exports your Kindle library titles
- Automatically clicks **Load more titles**
- Removes duplicate titles
- Saves the results to `books.txt`
- Built with Playwright

---

## Requirements

- Python 3.12 or newer (or whatever version you're using)
- Google Chrome or Microsoft Edge

---

## Installation

```bash
git clone https://github.com/YOURUSERNAME/kindle-library-scraper.git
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
python kindle_library_scraper_v1.py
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
- Export ASINs
- Export cover URLs
- Command-line arguments (`--csv`, `--json`, `--headless`)

---

## License

MIT Licensell -r requirements.txt
playwright install

