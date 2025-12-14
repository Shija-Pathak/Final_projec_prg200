import re
from datetime import datetime, timezone

import requests
import pandas as pd
import streamlit as st
from bs4 import BeautifulSoup


st.set_page_config(page_title="Nepal News Now", page_icon="📰", layout="wide")
st.title("📰 Nepal News Now")
st.caption("A Python-based news aggregator (web extraction + Streamlit dashboard).")



SOURCES = {
    "The Kathmandu Post": {
        "type": "rss",
        "url": "https://kathmandupost.com/rss", 
        "default_country": "Nepal",
    },
    "OnlineKhabar English": {
        "type": "rss",
        "url": "https://english.onlinekhabar.com/feed",  
        "default_country": "Nepal",
    },
    "BBC News (World)": {
        "type": "rss",
        "url": "https://feeds.bbci.co.uk/news/world/rss.xml?edition=uk",  
        "default_country": "International",
    },
}


def clean_text(html_or_text: str) -> str:
    """Remove HTML and extra whitespace."""
    if not html_or_text:
        return ""
    soup = BeautifulSoup(html_or_text, "html.parser")
    text = soup.get_text(" ", strip=True)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def parse_pubdate(raw: str):
    """
    Try to parse RSS pubDate. If parsing fails, return None.
    We keep it simple (works for most RSS feeds).
    """
    if not raw:
        return None
 
    formats = [
        "%a, %d %b %Y %H:%M:%S %z",
        "%a, %d %b %Y %H:%M:%S %Z",
        "%Y-%m-%dT%H:%M:%S%z",
        "%Y-%m-%dT%H:%M:%S%Z",
    ]
    for fmt in formats:
        try:
            return datetime.strptime(raw.strip(), fmt)
        except Exception:
            pass
    return None


def categorize(title: str, summary: str) -> str:
    """
    Simple keyword-based categorization (works across all sources).
    You can expand keywords anytime.
    """
    text = f"{title} {summary}".lower()

    rules = {
        "Politics": ["politic", "government", "parliament", "minister", "election", "party", "uml", "congress", "rpp"],
        "Sports": ["sport", "cricket", "football", "match", "tournament", "npl", "ipl", "goal"],
        "Business": ["business", "market", "stock", "nepse", "bank", "finance", "economy", "trade", "gold"],
        "Technology": ["tech", "ai", "software", "cyber", "internet", "google", "nvidia", "tiktok"],
        "Health": ["health", "hospital", "dengue", "diabetes", "hypertension", "virus"],
        "World": ["world", "international", "global", "war", "border", "foreign", "united nations"],
        "Lifestyle": ["lifestyle", "food", "travel", "art", "culture", "fashion", "tourism"],
    }

    for cat, keywords in rules.items():
        if any(k in text for k in keywords):
            return cat
    return "General"


def fetch_rss(source_name: str, url: str):
    """
    Fetch RSS feed and extract:
    title, link, published time, summary/description
    """
    headers = {
        "User-Agent": "Mozilla/5.0 (News Aggregator for Education/Lab Project)"
    }
    r = requests.get(url, headers=headers, timeout=20)
    r.raise_for_status()

    soup = BeautifulSoup(r.text, "xml")  # RSS is XML

    items = []
    for item in soup.find_all("item"):
        title = clean_text(item.title.text if item.title else "")
        link = item.link.text.strip() if item.link else ""
        pub_raw = item.pubDate.text.strip() if item.pubDate else ""
        desc_raw = item.description.text if item.description else ""

        published = parse_pubdate(pub_raw)
        summary = clean_text(desc_raw)

        items.append(
            {
                "source": source_name,
                "title": title,
                "summary": summary,
                "link": link,
                "published_raw": pub_raw,
                "published": published,
                "category": categorize(title, summary),
            }
        )

    return items


def load_all_news(selected_sources):
    all_items = []
    for name in selected_sources:
        meta = SOURCES[name]
        if meta["type"] == "rss":
            try:
                all_items.extend(fetch_rss(name, meta["url"]))
            except Exception as e:
                st.warning(f"Could not fetch {name}: {e}")
    return all_items



with st.sidebar:
    st.header("Filters")

    chosen_sources = st.multiselect(
        "Select sources",
        options=list(SOURCES.keys()),
        default=list(SOURCES.keys()),
    )

    keyword = st.text_input("Search keyword (title/summary)", "")

    category = st.selectbox(
        "Category",
        ["All", "General", "Politics", "Sports", "Business", "Technology", "Health", "World", "Lifestyle"],
        index=0,
    )

    max_items = st.slider("Number of articles to display", 5, 50, 20)

    sort_newest = st.toggle("Sort by newest first", value=True)



if not chosen_sources:
    st.info("Select at least one source to load news.")
    st.stop()

news_items = load_all_news(chosen_sources)

df = pd.DataFrame(news_items)

if df.empty:
    st.warning("No articles found (or sources unavailable). Try again later.")
    st.stop()


df["published"] = pd.to_datetime(df["published"], errors="coerce")
df["published_display"] = df["published"].dt.strftime("%Y-%m-%d %H:%M").fillna(df["published_raw"])


if keyword.strip():
    k = keyword.strip().lower()
    df = df[df["title"].str.lower().str.contains(k) | df["summary"].str.lower().str.contains(k)]

if category != "All":
    df = df[df["category"] == category]

if sort_newest:
    df = df.sort_values(by="published", ascending=False, na_position="last")
else:
    df = df.sort_values(by="source")

df = df.head(max_items).reset_index(drop=True)

col1, col2 = st.columns([2, 1], gap="large")

with col1:
    st.subheader("Top Headlines")
    for i, row in df.iterrows():
        st.markdown(f"### {i+1}. {row['title']}")
        st.write(f"**Source:** {row['source']}  |  **Category:** {row['category']}  |  **Published:** {row['published_display']}")
        if row["summary"]:
            st.write(row["summary"])
        if row["link"]:
            st.markdown(f"[Read full article]({row['link']})")
        st.divider()

with col2:
    st.subheader("Table View (Pandas)")
    table_df = df[["published_display", "source", "category", "title", "link"]].rename(
        columns={
            "published_display": "published",
        }
    )
    st.dataframe(table_df, use_container_width=True)

    st.subheader("Download")
    csv = table_df.to_csv(index=False).encode("utf-8")
    st.download_button("Download CSV", csv, file_name="nepal_news_now.csv", mime="text/csv")
