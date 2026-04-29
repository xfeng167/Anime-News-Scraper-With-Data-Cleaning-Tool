import csv

def clean_text(text):
    if not text:
        return ""
    text = text.strip()  # Remove leading and trailing spaces
    text = ' '.join(text.split())  # Replace multiple spaces/newlines with a single space
    return text


def clean_news_items(items):
    cleaned = []
    seen_links = set()
    for item in items:
        title = clean_text(item.get("title", ""))
        link = clean_text(item.get("link", ""))

        if not title or not link:
            continue  # Skip items with missing title or link

        if link in seen_links:
            continue  # Skip duplicate links

        seen_links.add(link)
        cleaned_item = {"title": title, "link": link}
        if "image_url" in item:
            cleaned_item["image_url"] = item["image_url"]
        cleaned.append(cleaned_item)
    return cleaned


def print_news_items(items):
    for i, item in enumerate(items[:10], start=1):
        print(f"{i}. Title: {item['title']}")
        print(f"   Link: {item['link']}")
        if item.get('image_url'):
            print(f"   Image: {item['image_url']}")
        print()


def save_to_csv(items, filename):
    with open(filename, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(["title", "link", "image_url"])  # Write header
        for item in items:
            writer.writerow([item["title"], item["link"], item.get("image_url", "")])