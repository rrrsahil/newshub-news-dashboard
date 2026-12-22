
import requests

from config import API_KEY, BASE_URL, DEFAULT_PAGE_SIZE


def fetch_news(
    query,
    from_date=None,
    to_date=None,
    language="en",
    sort_by="publishedAt",
    page=1,
    page_size=DEFAULT_PAGE_SIZE
):

    params = {
        "q": query,
        "apiKey": API_KEY,
        "sortBy": sort_by,
        "page": page,
        "pageSize": page_size
    }

    if from_date:
        params["from"] = from_date

    if to_date:
        params["to"] = to_date

    if language != "all":
        params["language"] = language

    try:
        response = requests.get(
            BASE_URL,
            params=params,
            timeout=20
        )

        response.raise_for_status()

        data = response.json()

        if data.get("status") != "ok":
            raise Exception(
                data.get("message", "Unknown API error")
            )

        return {
            "articles": data.get("articles", []),
            "total_results": data.get("totalResults", 0)
        }

    except requests.exceptions.Timeout:
        raise Exception("API request timed out.")

    except requests.exceptions.HTTPError as e:
        try:
            message = response.json().get("message", str(e))
        except ValueError:
            message = str(e)

        raise Exception(f"HTTP Error: {message}")

    except requests.exceptions.RequestException as e:
        raise Exception(f"Network Error: {e}")

    except ValueError:
        raise Exception("Invalid JSON response.")
