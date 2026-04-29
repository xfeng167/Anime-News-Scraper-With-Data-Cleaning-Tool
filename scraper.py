import requests
from bs4 import BeautifulSoup


def fetch_webpage(url):
    try:
        response = requests.get(url)
        response.raise_for_status()  # Check if the request was successful
        return response.text
    except requests.RequestException as e:
        print(f"Error fetching webpage: {e}")
        return None 
    


def parse_news_items(html):
    soup = BeautifulSoup(html, 'html.parser')
    news_items = []

    # Match the current news block structure on Anime News Network
    articles = soup.select('div.herald.box.news.t-news')
    if not articles:
        articles = soup.find_all('div', class_='news-item')

    for article in articles:
        title_tag = article.select_one('h3 > a') or article.find('a', href=True)
        if title_tag:
            title = title_tag.get_text()
            link = title_tag['href']
            if link.startswith('/'):
                link = f"https://www.animenewsnetwork.com{link}"

            img_url = None
            thumbnail = article.select_one('div.thumbnail.lazyload')
            if thumbnail and thumbnail.has_attr('data-src'):
                img_src = thumbnail['data-src']
                if img_src.startswith('/'):
                    img_url = f"https://www.animenewsnetwork.com{img_src}"
                else:
                    img_url = img_src
            else:
                img_tag = article.find('img')
                if img_tag and img_tag.has_attr('src'):
                    img_src = img_tag['src']
                    if img_src.startswith('/'):
                        img_url = f"https://www.animenewsnetwork.com{img_src}"
                    else:
                        img_url = img_src

            news_items.append({"title": title, "link": link, "image_url": img_url})
    return news_items   

