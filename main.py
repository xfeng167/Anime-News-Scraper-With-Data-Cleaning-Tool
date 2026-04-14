from scraper import fetch_webpage, parse_news_items
from utils import clean_news_items, print_news_items, save_to_csv


def main():
    url = "https://www.animenewsnetwork.com/news/"

    print("Fetching webpage...")
    html = fetch_webpage(url)

    if not html:
        print("Failed to fetch webpage.")
        return

    print("Webpage fetched successfully.\n")
    print("Parsing news items...")

    raw_items = parse_news_items(html)

    if not raw_items:
        print("No news items found.")
        return

    print(f"Found {len(raw_items)} news items.\n")

    cleaned_items = clean_news_items(raw_items)

    print("Cleaned Results:")
    print_news_items(cleaned_items)

    save_to_csv(cleaned_items, "anime_news.csv")
    print("\nData saved to anime_news.csv")


if __name__ == "__main__":
    main()
