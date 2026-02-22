🚀 Social Saver
Cognitive Layer Engine
🧠 Problem Statement

Millions of people save Instagram reels, ideas, and useful links but rarely revisit them. Valuable information becomes buried and effectively lost.

Social Saver is a Cognitive Layer Engine designed to transform scattered saved links into an organized, searchable, and intelligently resurfaced knowledge system.

🏗 System Architecture
1️⃣ Ingestion Layer

WhatsApp → Twilio Webhook → FastAPI Backend

Handles incoming messages and routes them into the processing pipeline.

2️⃣ Processing Layer

Classification Engine → Importance Scoring → Explainable Reasoning

Analyzes content, assigns category, computes score, and generates transparent explanation.

3️⃣ Storage Layer

SQLite Database

Stores structured posts with category, score, and timestamp.

4️⃣ Intelligence Layer

Clustering → Smart Resurfacing

Groups related posts and prioritizes high-value insights.

5️⃣ Presentation Layer

Streamlit Dashboard

Provides clean visualization, filtering, and rediscovery features.

🔍 Explainable Classification

Each post is:

Categorized into:

Tech

Fitness

Health

Food

Travel

Education

Motivation

General

Assigned a numerical importance score

Provided with transparent reasoning based on detected keywords

Example Output
Categorized as Tech because keywords detected: python, github, coding

This guarantees that every classification decision is interpretable and evidence-backed.

📊 Importance Scoring Logic

Scoring is computed using:

+2 points for each matched category keyword

+1 bonus point if content length exceeds threshold

Higher scores indicate higher informational density and potential long-term value.

🗂 Thematic Clustering

The /clusters endpoint groups posts by category.

Example Structure
Tech (4 posts)
Fitness (3 posts)
Travel (2 posts)

This forms structured thematic clusters for intuitive knowledge navigation.

🧠 Smart Resurfacing

The /resurface endpoint:

Returns the highest-scoring post

Simulates intelligent memory prioritization

Surfaces high-signal insights from stored data

This mimics a cognitive recall mechanism.

🔎 Search Functionality

Users can search posts by:

Keyword

Category

This enables fast and efficient retrieval of stored insights.

🎨 Dashboard Features

Modern, responsive UI

Category filtering

Visible importance scores

Cluster visualization

“Rediscover Top Insight” button

Category distribution chart

🛠 How To Run Locally
Step 1: Install Dependencies
pip install -r requirements.txt
Step 2: Start Backend
uvicorn backend:app --reload

Backend runs at:

http://localhost:8000
Step 3: Start Frontend
streamlit run frontend.py


🎥 Demo Video

https://drive.google.com/file/d/1A1T5oKuhwTOKCZJmSoz98a9_FCraRote/view?usp=sharing

Add your demo video link here.

🔮 Future Improvements

Semantic embedding-based classification

Vector similarity search

Time-decay scoring for adaptive resurfacing

Multi-user authentication system

PostgreSQL for production scalability

Automated scheduled resurfacing notifications

👤 Author

Chinmaya Satyam K
Hack the Thread – NITK Surathkal
Individual Submission

