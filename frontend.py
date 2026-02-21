import streamlit as st
import requests
import random
import pandas as pd

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="Social Saver", layout="wide")

API_BASE =  "http://localhost:8000"

# ---------------- MODERN PROTEX-STYLE CSS ----------------
st.markdown("""
<style>

.stApp {
    background: linear-gradient(135deg, #0f172a, #1e293b);
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

.hero {
    padding: 60px;
    border-radius: 25px;
    background: linear-gradient(135deg, #1e293b, #111827);
    box-shadow: 0px 20px 60px rgba(0,0,0,0.6);
    margin-bottom: 50px;
    text-align: center;
}

.stat-card {
    background: linear-gradient(145deg, #111827, #1f2937);
    padding: 30px;
    border-radius: 20px;
    text-align: center;
    box-shadow: 0px 10px 30px rgba(0,0,0,0.5);
}

.card {
    background: linear-gradient(145deg, #111827, #1f2937);
    padding: 25px;
    border-radius: 20px;
    margin-bottom: 30px;
    box-shadow: 0px 10px 30px rgba(0,0,0,0.4);
    transition: all 0.3s ease;
}

.card:hover {
    transform: translateY(-10px);
    box-shadow: 0px 20px 50px rgba(0,0,0,0.7);
}

.badge {
    padding: 8px 18px;
    border-radius: 40px;
    font-size: 12px;
    font-weight: bold;
    display: inline-block;
    margin-bottom: 10px;
    background: linear-gradient(90deg, #6366F1, #4F8BF9);
    color: white;
}

.score-badge {
    padding: 6px 14px;
    border-radius: 30px;
    font-size: 11px;
    font-weight: bold;
    background: linear-gradient(90deg, #f59e0b, #f97316);
    color: white;
    margin-left: 8px;
}

a {
    color: #60a5fa !important;
    font-weight: bold;
    text-decoration: none;
}

section[data-testid="stSidebar"] {
    background: #0f172a;
}

.cluster-box {
    background: #111827;
    padding: 20px;
    border-radius: 15px;
    margin-bottom: 25px;
}

</style>
""", unsafe_allow_html=True)

# ---------------- FETCH FUNCTIONS ----------------
def fetch_all():
    try:
        return requests.get(f"{API_BASE}/all").json()
    except:
        return None

def search_posts(q):
    try:
        return requests.get(f"{API_BASE}/search?q={q}").json()
    except:
        return None

def fetch_resurface():
    try:
        return requests.get(f"{API_BASE}/resurface").json()
    except:
        return None

def fetch_clusters():
    try:
        return requests.get(f"{API_BASE}/clusters").json()
    except:
        return None

# ---------------- HERO ----------------
st.markdown("""
<div class="hero">
    <h1 style="font-size:48px;">🚀 Social Saver Dashboard</h1>
    <p style="font-size:20px; opacity:0.8;">
        AI Categorization • Smart Clustering • Intelligent Resurfacing
    </p>
</div>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------
with st.sidebar:
    st.header("⚙ Controls")
    query = st.text_input("🔍 Search")
    if st.button("🔄 Refresh"):
        st.rerun()

# ---------------- LOAD DATA ----------------
if query:
    data = search_posts(query)
else:
    data = fetch_all()

if data is None:
    st.error("🚨 Backend not reachable.")
    st.stop()

if len(data) == 0:
    st.warning("No posts found.")
    st.stop()

data = list(reversed(data))
categories = sorted(list(set([post["category"] for post in data])))

with st.sidebar:
    selected_category = st.selectbox("📂 Filter by Category", ["All"] + categories)

if selected_category != "All":
    data = [post for post in data if post["category"] == selected_category]

# ---------------- STATS ----------------
col1, col2, col3 = st.columns(3)

col1.markdown(f"<div class='stat-card'><h1>{len(data)}</h1><p>Total Posts</p></div>", unsafe_allow_html=True)
col2.markdown(f"<div class='stat-card'><h1>{len(categories)}</h1><p>Categories</p></div>", unsafe_allow_html=True)
col3.markdown(f"<div class='stat-card'><h1>{max([post['id'] for post in data])}</h1><p>Latest ID</p></div>", unsafe_allow_html=True)

st.divider()

# ---------------- REDISCOVER TOP INSIGHT ----------------
st.subheader("🧠 Rediscover Top Insight")

if st.button("✨ Rediscover Top Insight"):
    res = fetch_resurface()
    if res:
        st.markdown(f"""
        <div class="card">
            <div class="badge">{res.get('category')}</div>
            <span class="score-badge">Score: {res.get('score')}</span>
            <p>{res.get('summary')}</p>
            <a href="{res.get('link')}" target="_blank">🔗 View Post</a>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.error("Resurface endpoint not available.")

st.divider()

# ---------------- CATEGORY DISTRIBUTION ----------------
st.subheader("📊 Category Distribution")
df = pd.DataFrame(data)
st.bar_chart(df["category"].value_counts())

st.divider()

# ---------------- VIEW CLUSTERS ----------------
st.subheader("🗂 View Clusters")

if st.button("📦 Load Clusters"):
    clusters = fetch_clusters()
    if clusters:
        for category, posts in clusters.items():
            st.markdown(f"<div class='cluster-box'><h3>{category} ({len(posts)} posts)</h3>", unsafe_allow_html=True)
            for post in posts:
                st.markdown(f"""
                <div class="card">
                    <span class="score-badge">Score: {post.get('score')}</span>
                    <p>{post.get('summary')}</p>
                    <a href="{post.get('link')}" target="_blank">🔗 View Post</a>
                </div>
                """, unsafe_allow_html=True)
            st.markdown("</div>", unsafe_allow_html=True)
    else:
        st.error("Cluster endpoint not available.")

st.divider()

# ---------------- POSTS GRID ----------------
col1, col2 = st.columns(2)

for index, post in enumerate(data):
    with (col1 if index % 2 == 0 else col2):
        st.markdown(f"""
        <div class="card">
            <div class="badge">{post['category']}</div>
            <span class="score-badge">Score: {post.get('score')}</span>
            <p>{post['summary']}</p>
            <a href="{post['link']}" target="_blank">🔗 View Post</a>
            <br><small>🕒 {post['created_at']}</small>
        </div>
        """, unsafe_allow_html=True)