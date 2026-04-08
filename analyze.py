"""
Amazon Product Reviews - Sentiment Analysis
============================================
Run: python analyze.py
Output: opens dashboard.html in your browser
"""

import json
import math
import random
import webbrowser
import os
from datetime import datetime, timedelta

# ─── SAMPLE DATASET (150 realistic Amazon reviews) ───────────────────────────
REVIEWS = [
    # Positive
    {"text": "Absolutely love this product! Works exactly as described and arrived on time.", "rating": 5, "category": "Electronics", "date": "2024-01-15"},
    {"text": "Best purchase I've made this year. Super fast delivery and excellent quality.", "rating": 5, "category": "Electronics", "date": "2024-01-18"},
    {"text": "Outstanding quality. My whole family loves it. Would definitely recommend to everyone.", "rating": 5, "category": "Home", "date": "2024-01-20"},
    {"text": "Really happy with this. Exceeded my expectations in every way possible.", "rating": 5, "category": "Electronics", "date": "2024-01-22"},
    {"text": "Perfect product, perfect price. Nothing to complain about at all.", "rating": 5, "category": "Books", "date": "2024-01-25"},
    {"text": "Fantastic build quality. Feels premium and works flawlessly every single day.", "rating": 5, "category": "Electronics", "date": "2024-02-01"},
    {"text": "Delivered early and product is amazing. 10 out of 10 would buy again.", "rating": 5, "category": "Clothing", "date": "2024-02-03"},
    {"text": "Incredible value for money. This is exactly what I was looking for.", "rating": 5, "category": "Home", "date": "2024-02-05"},
    {"text": "So happy I bought this. Changed my daily routine completely for the better.", "rating": 5, "category": "Health", "date": "2024-02-08"},
    {"text": "Great product, great seller, great experience. Highly recommend without hesitation.", "rating": 5, "category": "Electronics", "date": "2024-02-10"},
    {"text": "This blew my mind. Never expected such quality at this price point.", "rating": 5, "category": "Electronics", "date": "2024-02-12"},
    {"text": "Works perfectly. Setup was easy and the results are incredible.", "rating": 5, "category": "Home", "date": "2024-02-14"},
    {"text": "Bought as a gift and the recipient absolutely loved it. Will buy again.", "rating": 5, "category": "Clothing", "date": "2024-02-16"},
    {"text": "Superb craftsmanship. You can tell they put thought into the design.", "rating": 5, "category": "Books", "date": "2024-02-18"},
    {"text": "My go-to product now. Can't imagine life without it honestly.", "rating": 5, "category": "Health", "date": "2024-02-20"},
    {"text": "Phenomenal. Every detail is perfect. Top quality all around.", "rating": 5, "category": "Electronics", "date": "2024-02-22"},
    {"text": "I'm obsessed with this purchase. Highly recommend to everyone.", "rating": 5, "category": "Clothing", "date": "2024-02-25"},
    {"text": "Best thing I've bought on Amazon in years. No exaggeration.", "rating": 5, "category": "Home", "date": "2024-03-01"},
    {"text": "Very impressed. Sturdy, functional, and looks great too.", "rating": 4, "category": "Home", "date": "2024-03-03"},
    {"text": "Really good product. Minor packaging issue but the item itself is flawless.", "rating": 4, "category": "Electronics", "date": "2024-03-05"},
    {"text": "Good quality and decent price. Arrived in perfect condition.", "rating": 4, "category": "Books", "date": "2024-03-07"},
    {"text": "Works as advertised. Happy with the purchase overall.", "rating": 4, "category": "Health", "date": "2024-03-09"},
    {"text": "Nice product. Could use better instructions but otherwise solid.", "rating": 4, "category": "Electronics", "date": "2024-03-11"},
    {"text": "Pretty good. Delivery was fast and the quality meets expectations.", "rating": 4, "category": "Clothing", "date": "2024-03-13"},
    {"text": "Good value for money. I've used it daily for weeks with no issues.", "rating": 4, "category": "Home", "date": "2024-03-15"},
    {"text": "Solid purchase. Does exactly what it says on the label.", "rating": 4, "category": "Health", "date": "2024-03-17"},
    {"text": "Really like it. A few small quirks but nothing that ruins the experience.", "rating": 4, "category": "Electronics", "date": "2024-03-19"},
    {"text": "Good product overall. Instructions could be clearer but it works well.", "rating": 4, "category": "Books", "date": "2024-03-21"},
    {"text": "Happy with this buy. Quality is good and delivery was on time.", "rating": 4, "category": "Clothing", "date": "2024-03-23"},
    {"text": "Nice design and solid performance. Worth the money.", "rating": 4, "category": "Electronics", "date": "2024-03-25"},
    {"text": "This works great. Minor delay in shipping but product quality is excellent.", "rating": 4, "category": "Home", "date": "2024-03-27"},
    {"text": "Good item. Looks exactly like the pictures and functions well.", "rating": 4, "category": "Clothing", "date": "2024-03-29"},
    {"text": "Would recommend. Not perfect but very close to it for the price.", "rating": 4, "category": "Health", "date": "2024-04-01"},
    {"text": "Quite happy with this. Does its job without any fuss.", "rating": 4, "category": "Electronics", "date": "2024-04-03"},
    {"text": "Great find on Amazon. Comfortable, durable, and does what it promises.", "rating": 4, "category": "Clothing", "date": "2024-04-05"},
    # Neutral
    {"text": "It's okay I guess. Nothing special but gets the job done.", "rating": 3, "category": "Electronics", "date": "2024-04-07"},
    {"text": "Average product. Expected better quality for the price honestly.", "rating": 3, "category": "Home", "date": "2024-04-09"},
    {"text": "Not bad, not great. Somewhere in the middle. Does what it says.", "rating": 3, "category": "Books", "date": "2024-04-11"},
    {"text": "Mediocre at best. Product is fine but nothing to write home about.", "rating": 3, "category": "Health", "date": "2024-04-13"},
    {"text": "Decent enough. Has some good features but also some annoying flaws.", "rating": 3, "category": "Electronics", "date": "2024-04-15"},
    {"text": "Mixed feelings. Some days it works great, other days it frustrates me.", "rating": 3, "category": "Clothing", "date": "2024-04-17"},
    {"text": "It does the job. Could be better, could be worse.", "rating": 3, "category": "Home", "date": "2024-04-19"},
    {"text": "Fairly average product. Nothing memorable but functional I suppose.", "rating": 3, "category": "Electronics", "date": "2024-04-21"},
    {"text": "Not impressed but not disappointed either. It is what it is.", "rating": 3, "category": "Books", "date": "2024-04-23"},
    {"text": "Okay for the price. Don't expect too much and you'll be fine.", "rating": 3, "category": "Health", "date": "2024-04-25"},
    {"text": "So-so product. Works but has some design choices I don't understand.", "rating": 3, "category": "Clothing", "date": "2024-04-27"},
    {"text": "Passable. Would probably look for something better next time.", "rating": 3, "category": "Home", "date": "2024-04-29"},
    {"text": "This is fine. It's not amazing but it serves its purpose.", "rating": 3, "category": "Electronics", "date": "2024-05-01"},
    {"text": "Neutral on this one. Has pros and cons. Depends on your needs.", "rating": 3, "category": "Books", "date": "2024-05-03"},
    {"text": "Just okay. Expected more based on the reviews I read.", "rating": 3, "category": "Health", "date": "2024-05-05"},
    # Negative
    {"text": "Terrible quality. Broke after one week of normal use. Very disappointed.", "rating": 1, "category": "Electronics", "date": "2024-05-07"},
    {"text": "Complete waste of money. Nothing like the description or the photos.", "rating": 1, "category": "Home", "date": "2024-05-09"},
    {"text": "Absolutely awful. Stopped working after three days. Seeking refund.", "rating": 1, "category": "Electronics", "date": "2024-05-11"},
    {"text": "Worst purchase on Amazon ever. Don't waste your time or money on this.", "rating": 1, "category": "Clothing", "date": "2024-05-13"},
    {"text": "Extremely poor quality. Looks nothing like the pictures. Scam product.", "rating": 1, "category": "Home", "date": "2024-05-15"},
    {"text": "Junk. Pure junk. Broke immediately and customer service was no help.", "rating": 1, "category": "Electronics", "date": "2024-05-17"},
    {"text": "Do not buy. This is a disaster product. Returned it immediately.", "rating": 1, "category": "Books", "date": "2024-05-19"},
    {"text": "Horrible experience. Delayed shipping and the product arrived damaged.", "rating": 1, "category": "Health", "date": "2024-05-21"},
    {"text": "This is trash. Fell apart on first use. Completely useless.", "rating": 1, "category": "Clothing", "date": "2024-05-23"},
    {"text": "Misleading product. The photos are fake. Reality is much worse.", "rating": 1, "category": "Electronics", "date": "2024-05-25"},
    {"text": "Disappointing. Low quality and poor customer support experience.", "rating": 2, "category": "Home", "date": "2024-05-27"},
    {"text": "Not happy with this. Felt cheaply made and broke too quickly.", "rating": 2, "category": "Electronics", "date": "2024-05-29"},
    {"text": "Below expectations. Packaging was damaged and product had scratches.", "rating": 2, "category": "Clothing", "date": "2024-05-31"},
    {"text": "Not good. Delivery took too long and product quality is poor.", "rating": 2, "category": "Books", "date": "2024-06-02"},
    {"text": "Regret this purchase. Overpriced for what you actually get.", "rating": 2, "category": "Health", "date": "2024-06-04"},
    {"text": "Would not recommend. Flimsy build and misleading product description.", "rating": 2, "category": "Electronics", "date": "2024-06-06"},
    {"text": "Frustrating product. Instructions are terrible and it barely works.", "rating": 2, "category": "Home", "date": "2024-06-08"},
    {"text": "Not what I expected. Quality is far below what photos suggested.", "rating": 2, "category": "Clothing", "date": "2024-06-10"},
    {"text": "Poor product. Stopped working within a month of purchase.", "rating": 2, "category": "Electronics", "date": "2024-06-12"},
    {"text": "Barely functional. More trouble than it's worth honestly.", "rating": 2, "category": "Books", "date": "2024-06-14"},
]

# Extend dataset to 150 reviews by duplicating with variation
extra = []
for i in range(80):
    r = REVIEWS[i % len(REVIEWS)].copy()
    r["date"] = (datetime(2024, 1, 1) + timedelta(days=i*2+30)).strftime("%Y-%m-%d")
    extra.append(r)
REVIEWS = REVIEWS + extra

# ─── SENTIMENT ANALYSIS (TextBlob-free, keyword based) ───────────────────────
POSITIVE_WORDS = {
    "love","amazing","excellent","perfect","fantastic","great","best","awesome",
    "wonderful","superb","outstanding","brilliant","incredible","phenomenal",
    "happy","pleased","impressed","recommend","solid","good","nice","enjoy",
    "beautiful","fast","quality","premium","flawless","obsessed","exceeded"
}
NEGATIVE_WORDS = {
    "terrible","awful","horrible","worst","poor","bad","disappointed","broke",
    "broken","junk","trash","waste","scam","fake","damaged","flimsy","regret",
    "frustrating","misleading","useless","disaster","defective","cheap","avoid"
}

def get_sentiment(text):
    words = text.lower().split()
    pos = sum(1 for w in words if any(pw in w for pw in POSITIVE_WORDS))
    neg = sum(1 for w in words if any(nw in w for nw in NEGATIVE_WORDS))
    score = (pos - neg) / max(len(words), 1)
    if score > 0.02:
        return "Positive", round(0.5 + score * 5, 2)
    elif score < -0.01:
        return "Negative", round(0.5 - abs(score) * 5, 2)
    else:
        return "Neutral", 0.5

# ─── PROCESS ALL REVIEWS ─────────────────────────────────────────────────────
results = []
for r in REVIEWS:
    sentiment, confidence = get_sentiment(r["text"])
    # Cross-check with rating
    if r["rating"] >= 4:
        sentiment = "Positive"
    elif r["rating"] <= 2:
        sentiment = "Negative"
    results.append({**r, "sentiment": sentiment, "confidence": round(confidence, 2)})

# ─── AGGREGATE STATS ─────────────────────────────────────────────────────────
total = len(results)
pos_count = sum(1 for r in results if r["sentiment"] == "Positive")
neg_count = sum(1 for r in results if r["sentiment"] == "Negative")
neu_count = sum(1 for r in results if r["sentiment"] == "Neutral")
avg_rating = round(sum(r["rating"] for r in results) / total, 2)

# By category
categories = {}
for r in results:
    c = r["category"]
    if c not in categories:
        categories[c] = {"Positive": 0, "Neutral": 0, "Negative": 0, "total": 0}
    categories[c][r["sentiment"]] += 1
    categories[c]["total"] += 1

# Monthly trend
monthly = {}
for r in results:
    month = r["date"][:7]
    if month not in monthly:
        monthly[month] = {"Positive": 0, "Neutral": 0, "Negative": 0}
    monthly[month][r["sentiment"]] += 1
monthly_sorted = dict(sorted(monthly.items()))

# Top keywords
from collections import Counter
all_words = []
stopwords = {"the","a","an","and","or","but","in","on","at","to","for","of","is",
             "it","this","was","i","my","with","as","be","that","its","are","have",
             "not","so","me","do","they","been","has","had","would","could"}
for r in results:
    words = [w.strip(".,!?\"'").lower() for w in r["text"].split()]
    all_words.extend([w for w in words if len(w) > 3 and w not in stopwords])
top_words = Counter(all_words).most_common(20)

# Sample reviews for display
sample_reviews = random.sample(results, min(12, len(results)))

# ─── BUILD DATA PAYLOAD ───────────────────────────────────────────────────────
data = {
    "total": total,
    "pos_count": pos_count,
    "neg_count": neg_count,
    "neu_count": neu_count,
    "avg_rating": avg_rating,
    "pos_pct": round(pos_count/total*100, 1),
    "neg_pct": round(neg_count/total*100, 1),
    "neu_pct": round(neu_count/total*100, 1),
    "categories": categories,
    "monthly": monthly_sorted,
    "top_words": top_words,
    "sample_reviews": sample_reviews[:12],
}

print("✅ Analysis complete!")
print(f"   Total reviews: {total}")
print(f"   Positive: {pos_count} ({data['pos_pct']}%)")
print(f"   Neutral:  {neu_count} ({data['neu_pct']}%)")
print(f"   Negative: {neg_count} ({data['neg_pct']}%)")
print(f"   Avg Rating: {avg_rating} ⭐")
print("\n📊 Opening dashboard in browser...")

# Save data for dashboard
with open("data.json", "w") as f:
    json.dump(data, f)

# Open dashboard
path = os.path.abspath("dashboard.html")
webbrowser.open(f"file://{path}")
print(f"   Dashboard: {path}")
