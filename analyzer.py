
from collections import Counter


def get_top_sources(articles):

    sources = []

    for article in articles:

        source = article.get("source", {}).get("name")

        if source:
            sources.append(source)

    return Counter(sources).most_common(10)


def get_statistics(articles):

    total = len(articles)

    sources = get_top_sources(articles)

    authors = {
        article.get("author")
        for article in articles
        if article.get("author")
    }

    return {
        "total_articles": total,
        "total_sources": len(sources),
        "total_authors": len(authors),
        "top_sources": sources
    }
