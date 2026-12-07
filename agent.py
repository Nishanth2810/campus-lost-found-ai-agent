from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def _text_score(query, candidate):
    texts = [query or "", candidate or ""]
    if not any(t.strip() for t in texts):
        return 0.0
    try:
        matrix = TfidfVectorizer(stop_words="english", ngram_range=(1, 2)).fit_transform(texts)
        return float(cosine_similarity(matrix[0:1], matrix[1:2])[0][0])
    except ValueError:
        return 0.0

def find_matches(target, all_reports, limit=5):
    """Rank open reports of the opposite type using text, category and location."""
    opposite = "Found" if target["status"] == "Lost" else "Lost"
    results = []
    for item in all_reports:
        if item["id"] == target["id"] or item["status"] != opposite or item["is_closed"]:
            continue
        combined_target = f'{target["title"]}. {target["description"]}'
        combined_item = f'{item["title"]}. {item["description"]}'
        text = _text_score(combined_target, combined_item)
        category = 1.0 if target["category"].lower() == item["category"].lower() else 0.0
        loc = _text_score(target["location"], item["location"])
        # Weighted decision score: text 70%, category 20%, location 10%.
        score = (0.70 * text) + (0.20 * category) + (0.10 * loc)
        if score >= 0.08:
            decision = "High potential match" if score >= 0.55 else ("Possible match" if score >= 0.30 else "Low-confidence suggestion")
            results.append({
                **item,
                "score": score * 100,
                "text_score": text * 100,
                "category_score": category * 100,
                "location_score": loc * 100,
                "decision": decision
            })
    return sorted(results, key=lambda x: x["score"], reverse=True)[:limit]
