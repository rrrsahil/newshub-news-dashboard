
import json
import pandas as pd

from datetime import datetime, timezone
from config import HISTORY_FILE


def remove_duplicates(articles):
    unique_articles = []
    seen_urls = set()

    for article in articles:
        url = article.get("url")

        if not url or url in seen_urls:
            continue

        seen_urls.add(url)
        unique_articles.append(article)

    return unique_articles


def save_search_history(query, filters, total_results):

    history = load_search_history()

    record = {
        "query": query,
        "filters": filters,
        "total_results": total_results,
        "searched_at": datetime.now(timezone.utc).isoformat()
    }

    history.insert(0, record)

    # Keep latest 100 searches
    history = history[:100]

    with open(HISTORY_FILE, "w", encoding="utf-8") as file:
        json.dump(history, file, indent=4, ensure_ascii=False)


def load_search_history():

    if not HISTORY_FILE.exists():
        return []

    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    except (json.JSONDecodeError, OSError):
        return []


def export_json(articles):

    return json.dumps(
        articles,
        indent=4,
        ensure_ascii=False
    )


def export_csv(articles):

    rows = []

    for article in articles:

        rows.append({
            "Title": article.get("title"),
            "Author": article.get("author"),
            "Source": article.get("source", {}).get("name"),
            "Description": article.get("description"),
            "Published At": article.get("publishedAt"),
            "URL": article.get("url"),
            "Image": article.get("urlToImage")
        })

    df = pd.DataFrame(rows)

    return df.to_csv(index=False).encode("utf-8-sig")
