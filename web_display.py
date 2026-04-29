import streamlit as st
import pandas as pd
import os

st.set_page_config(
    page_title="Anime News Hub",
    page_icon="📰",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown(
    """
    <style>
    .stApp {
        background: #f5f5f7;
        color: #111;
    }
    .main-container {
        padding-top: 4rem;
        padding-bottom: 4rem;
    }
    .hero-title {
        font-size: 4rem;
        font-weight: 800;
        letter-spacing: -0.04em;
        margin-bottom: 0.6rem;
        color: #111;
    }
    .hero-subtitle {
        font-size: 1.25rem;
        color: #424245;
        line-height: 1.7;
        max-width: 740px;
        margin-bottom: 2rem;
    }
    .hero-note {
        color: #6e6e73;
        margin-top: 0.5rem;
    }
    .hero-card {
        background: white;
        border-radius: 32px;
        padding: 2rem;
        box-shadow: 0 20px 70px rgba(0,0,0,0.08);
        margin-top: 2rem;
    }
    .news-card {
        background: white;
        border-radius: 28px;
        padding: 1.5rem;
        margin-bottom: 1.5rem;
        box-shadow: 0 18px 40px rgba(0,0,0,0.08);
        transition: transform 0.2s ease, box-shadow 0.2s ease;
    }
    .news-card:hover {
        transform: translateY(-4px);
        box-shadow: 0 28px 55px rgba(0,0,0,0.12);
    }
    .news-image {
        width: 100%;
        border-radius: 22px;
        margin-bottom: 1.2rem;
        object-fit: cover;
    }
    .news-title {
        font-size: 1.4rem;
        font-weight: 700;
        margin-bottom: 0.75rem;
        color: #111;
    }
    .news-link {
        color: #0070f3;
        font-weight: 600;
        text-decoration: none;
    }
    .news-link:hover {
        text-decoration: underline;
    }
    .news-meta {
        color: #6e6e73;
        margin-bottom: 1rem;
    }
    .section-label {
        color: #6e6e73;
        text-transform: uppercase;
        letter-spacing: 0.18em;
        font-size: 0.85rem;
        margin-bottom: 0.75rem;
    }
    .footer-note {
        color: #6e6e73;
        padding-top: 2rem;
        border-top: 1px solid #e5e5ea;
    }
    .action-button {
        display: inline-flex;
        align-items: center;
        justify-content: center;
        background: #111;
        color: white;
        border-radius: 24px;
        padding: 0.85rem 1.5rem;
        font-weight: 600;
        text-decoration: none;
        box-shadow: 0 14px 30px rgba(0,0,0,0.12);
    }
    .action-button:hover {
        background: #000;
    }
    .grid-row {
        gap: 1.75rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown("<div class='main-container'>", unsafe_allow_html=True)

st.markdown("<div class='hero-card'>", unsafe_allow_html=True)
st.markdown("<div class='section-label'>Curated Anime Headlines</div>", unsafe_allow_html=True)
st.markdown("<div class='hero-title'>Anime news, presented with Apple-style minimalism.</div>", unsafe_allow_html=True)
st.markdown("<div class='hero-subtitle'>Explore the latest anime announcements, manga updates, and streaming headlines in a clean, polished interface inspired by Apple’s design philosophy.</div>", unsafe_allow_html=True)
st.markdown("<a class='action-button' href='#news-cards'>Browse Stories</a>", unsafe_allow_html=True)
st.markdown("</div>", unsafe_allow_html=True)

if not os.path.exists('anime_news.csv'):
    st.error("CSV file 'anime_news.csv' not found. Please run the scraper first to generate the data.")
    st.info("Run `python main.py` in your terminal to scrape the latest news.")
else:
    df = pd.read_csv('anime_news.csv')
    df = df.head(20)
    
    st.markdown("<div id='news-cards' class='section-label'>Latest Updates</div>", unsafe_allow_html=True)
    
    cols = st.columns(2)
    for i, row in df.iterrows():
        with cols[i % 2]:
            if pd.notna(row.get('image_url')) and row['image_url'] not in ['', 'https://www.animenewsnetwork.com/img/spacer.gif']:
                image_html = f"<img class='news-image' src='{row['image_url']}' alt='Article image'>"
            else:
                image_html = "<div class='news-image' style='display:flex;align-items:center;justify-content:center;background:#f2f2f7;color:#8e8e93;height:220px;'>No image available</div>"

            card_html = f"""
            <div class='news-card'>
                {image_html}
                <div class='news-meta'>Article {i + 1} • Anime News</div>
                <div class='news-title'>{row['title']}</div>
                <a class='news-link' href='{row['link']}' target='_blank'>Read full article</a>
            </div>
            """
            st.markdown(card_html, unsafe_allow_html=True)
    
    st.markdown("<div class='footer-note'>Data sourced from Anime News Network. Refresh by running the scraper again.</div>", unsafe_allow_html=True)

st.markdown("</div>", unsafe_allow_html=True)
