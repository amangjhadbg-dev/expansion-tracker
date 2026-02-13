import streamlit as st
import requests

# Your Credentials
API_KEY = "a4cd89ce908e4520b77303a84b61449b"

def get_market_signals():
    # Searching for growth keywords in business news
    query = "(expansion OR 'new facility' OR 'series funding' OR 'strategic partnership')"
    url = f"https://newsapi.org/v2/everything?q={query}&language=en&sortBy=publishedAt&apiKey={API_KEY}"
    response = requests.get(url).json()
    return response.get("articles", [])

st.set_page_config(page_title="Growth Intelligence", layout="wide")
st.title("📈 Strategic Growth & Expansion Tracker")
st.caption("Automated Market Intelligence for Operations & Strategy")

articles = get_market_signals()

if articles:
    for art in articles[:10]: # Displaying top 10 results
        with st.container():
            col1, col2 = st.columns([3, 1])
            with col1:
                st.subheader(art['title'])
                st.write(f"**Source:** {art['source']['name']} | **Date:** {art['publishedAt'][:10]}")
                st.write(art['description'])
            with col2:
                st.link_button("Analyze Signal", art['url'])
            st.divider()
else:
    st.error("No live signals found. Check API limit or query.")
