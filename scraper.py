import csv
from pathlib import Path
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup


BASE_URL = "https://books.toscrape.com/"
OUTPUT_DIR = Path(__file__).resolve().parent / "output"
OUTPUT_FILE = OUTPUT_DIR / "books.csv"

RATINGS = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5,
}


def get_page(url, session):
    """Download a webpage and return its HTML."""
    response = session.get(url, timeout=15)
    response.raise_for_status()
    return response.text


def extract_books(html, page_url):
    """Extract book information from one catalogue page."""
    soup = BeautifulSoup(html, "html.parser")
    cards = soup.select("article.product_pod")

    books = []

    for card in cards:
        title_element = card.select_one("h3 a")
        price_element = card.select_one(".price_color")
        stock_element = card.select_one(".availability")
        rating_element = card.select_one(".star-rating")

        if not title_element or not price_element:
            continue

        title = title_element.get("title", "").strip()

        if not title:
            continue

        price_text = price_element.get_text(strip=True)
        price_text = price_text.replace("£", "").replace("Â", "")

        try:
            price = float(price_text)
        except ValueError:
            continue

        stock_text = (
            stock_element.get_text(strip=True)
            if stock_element else ""
        )

        rating_classes = (
            rating_element.get("class", [])
            if rating_element else []
        )

        rating_name = next(
            (name for name in rating_classes if name in RATINGS),
            None
        )

        relative_url = title_element.get("href", "")
        product_url = urljoin(page_url, relative_url)

        books.append({
            "title": title,
            "price_gbp": f"{price:.2f}",
            "in_stock": "In stock" in stock_text,
            "star_rating": RATINGS.get(rating_name, 0),
            "product_url": product_url,
        })

    return books


def scrape_catalogue(max_pages=3):
    """Scrape a specified number of catalogue pages."""
    all_books = []
    seen_urls = set()

    with requests.Session() as session:
        session.headers.update({
            "User-Agent": "PortfolioCatalogueScraper/1.0"
        })

        for page_number in range(1, max_pages + 1):
            page_url = urljoin(
                BASE_URL,
                f"catalogue/page-{page_number}.html"
            )

            try:
                html = get_page(page_url, session)
            except requests.RequestException as error:
                print(f"Could not retrieve page {page_number}: {error}")
                continue

            books = extract_books(html, page_url)

            for book in books:
                if book["product_url"] in seen_urls:
                    continue

                seen_urls.add(book["product_url"])
                all_books.append(book)

            print(f"Page {page_number}: {len(books)} books found")

    return all_books


def save_to_csv(books):
    """Save extracted book information to CSV."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    fieldnames = [
        "title",
        "price_gbp",
        "in_stock",
        "star_rating",
        "product_url",
    ]

    with OUTPUT_FILE.open(
        "w",
        newline="",
        encoding="utf-8"
    ) as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(books)

    print(f"\nSaved {len(books)} books to {OUTPUT_FILE}")


def main():
    books = scrape_catalogue(max_pages=3)
    save_to_csv(books)


if __name__ == "__main__":
    main()
