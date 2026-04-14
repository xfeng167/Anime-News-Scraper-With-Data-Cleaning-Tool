# Anime News Scraper With Data Cleaning Tool

## 📌 Project Description
This project is a Python-based web scraping and data cleaning tool that extracts anime news from the Anime News Network website and converts unstructured HTML content into clean, structured data.
The project simulates a real-world data pipeline:
Data Collection → Data Extraction → Data Cleaning → Data Storage


## 🚀 Features
- Fetch webpage using requests
- Parse HTML using BeautifulSoup
- Extract news titles and links
- Clean raw data
- Save results to CSV

## 📁 Project Structure
anime-news-scraper-with-data-cleaning/
│
├── main.py          # Program entry point
├── scraper.py       # Web scraping & HTML parsing logic
├── utils.py         # Data cleaning & file handling
└── README.md        # Project documentation

## ▶️ How to Run
1. Install dependencies:
pip install requests beautifulsoup4

2. Run:
python main.py

## 📊 Example Terminal Output
Fetching webpage... 
Webpage fetched successfully. 

Parsing news items... 
Found 20 news items. 

Cleaned Results: 
1. Title: New Anime Film Reveals Trailer
    Link: https://www.animenewsnetwork.com/news/... 

2. Title: Manga Series Gets TV Anime Adaptation
    Link: https://www.animenewsnetwork.com/news/... 

Data saved to anime_news.csv

## 📄 Example CSV Output
title,link New Anime Film Reveals Trailer,https://www.animenewsnetwork.com/news/... Manga Series Gets TV Anime Adaptation,https://www.animenewsnetwork.com/news/...

## 🧠 Technical Concepts Covered
- HTTP Requests (requests)
- HTML Parsing (BeautifulSoup)
- DOM Traversal
- Data Cleaning Techniques
- File I/O (CSV writing)
- Modular Python Design

## ⚠️ Error Handling
The program handles:
- Network request failures
- Empty or missing HTML elements
- Invalid or incomplete data entries

## 🙋‍♀️ Author
Shirley Feng