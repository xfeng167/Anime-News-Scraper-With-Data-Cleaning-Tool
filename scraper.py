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
    articles = soup.find_all('div', class_='news-item')
    for article in articles:
        title_tag = article.find('a')
        if title_tag:
            title = title_tag.get_text()
            link = title_tag['href']
            news_items.append({"title": title, "link": link})
    return news_items   

