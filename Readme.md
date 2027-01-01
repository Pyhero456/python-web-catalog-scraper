
# Python Web Catalogue Scraper

A Python web scraping project that extracts structured
book catalogue information and exports it to CSV.

## Features

- Multi-page catalogue scraping
- Product title extraction
- Price extraction
- Availability detection
- Star rating conversion
- Duplicate removal
- Absolute product URLs
- CSV export
- HTTP error handling and request timeouts

## Technologies

- Python
- Requests
- BeautifulSoup
- CSV

## Installation

Clone the repository:

```bash
git clone https://github.com/Pyhero456/python-web-catalog-scraper.git
cd python-web-catalog-scraper
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

```bash
python scraper.py
```

The extracted data is saved to:

`output/books.csv`

## Data Source

This project uses Books to Scrape,
a website designed for practising web scraping.

https://books.toscrape.com/

## Disclaimer

This project is for educational and portfolio
demonstration purposes.
Always respect website terms, access restrictions
and applicable data protection requirements.
