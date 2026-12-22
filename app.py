
import streamlit as st
import pandas as pd
import plotly.express as px

from datetime import date, timedelta

from news_api import fetch_news
from storage import (
    remove_duplicates,
    save_search_history,
    load_search_history,
    export_json,
    export_csv
)


# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="NewsHub | News Dashboard",
    page_icon="📰",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =====================================================
# CUSTOM CSS
# =====================================================

st.markdown("""
<style>

#MainMenu {visibility: hidden;}
footer {visibility: hidden;}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1450px;
}

[data-testid="stSidebar"] {
    border-right: 1px solid rgba(128,128,128,0.2);
}

.hero {
    padding: 25px 28px;
    border-radius: 15px;
    background: linear-gradient(120deg, #14213d, #264b78);
    color: white;
    margin-bottom: 25px;
}

.hero h1 {
    color: white;
    font-size: 32px;
    margin-bottom: 5px;
}

.hero p {
    color: #dbeafe;
    margin-bottom: 0;
}

.section-heading {
    font-size: 21px;
    font-weight: 700;
    margin-top: 28px;
    margin-bottom: 15px;
}

.news-title {
    font-size: 17px;
    font-weight: 700;
    line-height: 1.5;
    margin-bottom: 8px;
}

.news-description {
    color: #777;
    font-size: 14px;
    line-height: 1.6;
}

.news-meta {
    font-size: 12px;
    color: #888;
    margin-bottom: 10px;
}

.small-label {
    color: #888;
    font-size: 12px;
    font-weight: 600;
}

div[data-testid="stMetric"] {
    border: 1px solid rgba(128,128,128,0.2);
    padding: 17px;
    border-radius: 12px;
    background: var(--secondary-background-color);
}

div[data-testid="stMetricLabel"] {
    font-size: 13px;
}

.stButton button,
.stDownloadButton button {
    border-radius: 8px;
    font-weight: 600;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# SESSION STATE
# =====================================================

defaults = {
    "search_params": None,
    "current_page": 1,
    "collected_articles": [],
    "page_cache": {},
    "history_saved": False,
    "last_error": None
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# =====================================================
# SIDEBAR
# =====================================================

with st.sidebar:

    st.title("📰 NewsHub")

    st.caption("News Search & Analytics")

    st.divider()

    st.subheader("⚙️ Search Filters")

    from_date = st.date_input(
        "From Date",
        value=date.today() - timedelta(days=30)
    )

    to_date = st.date_input(
        "To Date",
        value=date.today()
    )

    language = st.selectbox(
        "Language",
        ["en", "hi", "fr", "de", "es", "all"],
        format_func=lambda x: {
            "en": "English",
            "hi": "Hindi",
            "fr": "French",
            "de": "German",
            "es": "Spanish",
            "all": "All Languages"
        }[x]
    )

    sort_by = st.selectbox(
        "Sort Articles",
        ["publishedAt", "relevancy", "popularity"],
        format_func=lambda x: {
            "publishedAt": "Latest",
            "relevancy": "Relevance",
            "popularity": "Popularity"
        }[x]
    )

    page_size = st.selectbox(
        "Articles Per Page",
        [10, 20, 50, 100],
        index=1
    )

    st.divider()

    st.subheader("🕘 Recent Searches")

    history = load_search_history()

    if history:

        for item in history[:5]:

            st.write(
                f"🔎 {item.get('query', 'Unknown')}"
            )

            st.caption(
                item.get("searched_at", "")[:16]
            )

    else:
        st.caption("No search history yet.")

    st.divider()

    if st.button(
        "Clear Current Results",
        use_container_width=True
    ):

        st.session_state.search_params = None
        st.session_state.current_page = 1
        st.session_state.collected_articles = []
        st.session_state.page_cache = {}
        st.session_state.history_saved = False

        st.rerun()


# =====================================================
# HEADER
# =====================================================

st.markdown("""
<div class="hero">
    <h1>📰 NewsHub Dashboard</h1>
    <p>Discover, explore and analyze news from different sources.</p>
</div>
""", unsafe_allow_html=True)


# =====================================================
# SEARCH
# =====================================================

st.markdown(
    '<div class="section-heading">🔍 Search News</div>',
    unsafe_allow_html=True
)

with st.form("news_search"):

    col1, col2 = st.columns([5, 1])

    with col1:

        query = st.text_input(
            "Search Topic",
            placeholder="Try: Artificial Intelligence, Corona, Technology..."
        )

    with col2:

        st.write("")
        st.write("")

        search_button = st.form_submit_button(
            "Search",
            type="primary",
            use_container_width=True
        )


# =====================================================
# SEARCH VALIDATION
# =====================================================

if search_button:

    if not query.strip():

        st.error("Please enter a search topic.")

    elif from_date > to_date:

        st.error("From Date cannot be greater than To Date.")

    else:

        st.session_state.search_params = {
            "query": query.strip(),
            "from_date": from_date.isoformat(),
            "to_date": to_date.isoformat(),
            "language": language,
            "sort_by": sort_by,
            "page_size": page_size
        }

        st.session_state.current_page = 1
        st.session_state.collected_articles = []
        st.session_state.page_cache = {}
        st.session_state.history_saved = False
        st.session_state.last_error = None


# =====================================================
# FETCH NEWS
# =====================================================

params = st.session_state.search_params

if params:

    current_page = st.session_state.current_page

    cache_key = (
        params["query"],
        params["from_date"],
        params["to_date"],
        params["language"],
        params["sort_by"],
        params["page_size"],
        current_page
    )

    try:

        if cache_key in st.session_state.page_cache:

            result = st.session_state.page_cache[cache_key]

        else:

            with st.spinner("Fetching latest news..."):

                result = fetch_news(
                    query=params["query"],
                    from_date=params["from_date"],
                    to_date=params["to_date"],
                    language=params["language"],
                    sort_by=params["sort_by"],
                    page=current_page,
                    page_size=params["page_size"]
                )

            st.session_state.page_cache[cache_key] = result

        articles = remove_duplicates(result["articles"])

        total_results = result["total_results"]

        combined = (
            st.session_state.collected_articles + articles
        )

        st.session_state.collected_articles = remove_duplicates(
            combined
        )

        # Save history only once per search
        if not st.session_state.history_saved:

            save_search_history(
                params["query"],
                {
                    "from_date": params["from_date"],
                    "to_date": params["to_date"],
                    "language": params["language"],
                    "sort_by": params["sort_by"],
                    "page_size": params["page_size"]
                },
                total_results
            )

            st.session_state.history_saved = True


        # =================================================
        # DASHBOARD METRICS
        # =================================================

        collected = st.session_state.collected_articles

        sources = [
            a.get("source", {}).get("name")
            for a in collected
            if a.get("source", {}).get("name")
        ]

        unique_sources = len(set(sources))

        st.markdown(
            '<div class="section-heading">📊 Overview</div>',
            unsafe_allow_html=True
        )

        c1, c2, c3, c4 = st.columns(4)

        c1.metric(
            "Total Results",
            f"{total_results:,}"
        )

        c2.metric(
            "Current Page",
            current_page
        )

        c3.metric(
            "Collected News",
            len(collected)
        )

        c4.metric(
            "News Sources",
            unique_sources
        )


        # =================================================
        # TOP NEWS SOURCES
        # =================================================

        st.markdown(
            '<div class="section-heading">📊 Top News Sources</div>',
            unsafe_allow_html=True
        )

        if sources:

            source_counts = (
                pd.Series(sources)
                .value_counts()
                .head(10)
                .rename_axis("Source")
                .reset_index(name="Articles")
            )

            if len(source_counts) == 1:

                source_name = source_counts.iloc[0]["Source"]
                source_total = int(source_counts.iloc[0]["Articles"])

                st.info(
                    f"Currently, {source_name} is the only "
                    f"source represented in your collected news "
                    f"({source_total} articles). "
                    "Fetch more pages to compare additional sources."
                )

            else:

                chart_col, info_col = st.columns(
                    [3, 2],
                    gap="large"
                )

                with chart_col:

                    fig = px.bar(
                        source_counts.sort_values(
                            "Articles",
                            ascending=True
                        ),
                        x="Articles",
                        y="Source",
                        orientation="h",
                        text="Articles",
                        color="Articles",
                        color_continuous_scale="Blues",
                        title="Articles by Source"
                    )

                    fig.update_traces(
                        textposition="outside",
                        cliponaxis=False
                    )

                    fig.update_layout(
                        height=max(
                            260,
                            min(420, len(source_counts) * 48 + 100)
                        ),
                        margin=dict(
                            l=10,
                            r=35,
                            t=55,
                            b=20
                        ),
                        showlegend=False,
                        coloraxis_showscale=False,
                        xaxis_title="Number of Articles",
                        yaxis_title="",
                        plot_bgcolor="rgba(0,0,0,0)",
                        paper_bgcolor="rgba(0,0,0,0)",
                        font=dict(size=12)
                    )

                    st.plotly_chart(
                        fig,
                        use_container_width=True
                    )

                with info_col:

                    st.markdown("**Source Breakdown**")

                    st.dataframe(
                        source_counts,
                        use_container_width=True,
                        hide_index=True,
                        height=350
                    )

        else:

            st.info("Source information is not available.")


        # =================================================
        # NEWS ARTICLES
        # =================================================

        st.markdown(
            '<div class="section-heading">🗞️ News Articles</div>',
            unsafe_allow_html=True
        )

        st.caption(
            f"Showing {len(articles)} articles on page {current_page}"
        )

        if not articles:

            st.warning("No articles found for this search.")

        for index, article in enumerate(articles, start=1):

            title = article.get("title") or "Untitled Article"

            description = (
                article.get("description")
                or "No description available."
            )

            source = article.get("source") or {}

            source_name = source.get("name") or "Unknown Source"

            author = article.get("author") or "Unknown Author"

            published = article.get("publishedAt") or "Unknown Date"

            image_url = article.get("urlToImage")

            article_url = article.get("url")

            with st.container(border=True):

                image_col, content_col = st.columns(
                    [1, 3],
                    gap="large"
                )

                with image_col:

                    if image_url:

                        st.image(
                            image_url,
                            use_container_width=True
                        )

                    else:

                        st.markdown(
                            "### 📰"
                        )

                        st.caption("No image available")

                with content_col:

                    st.markdown(f"**{index}. {title}**")

                    st.caption(
                        f"📰 {source_name} | ✍️ {author} | 📅 {published}"
                    )

                    st.write(description)

                    if article_url:

                        st.link_button(
                            "Read Full Article ↗",
                            article_url
                        )


        # =================================================
        # PAGINATION
        # =================================================

        st.markdown(
            '<div class="section-heading">📄 Pagination</div>',
            unsafe_allow_html=True
        )

        page_size_value = params["page_size"]

        has_next = (
            current_page * page_size_value < total_results
        )

        prev_col, page_col, next_col = st.columns(
            [1, 2, 1]
        )

        with prev_col:

            if st.button(
                "← Previous",
                disabled=current_page <= 1,
                use_container_width=True
            ):

                st.session_state.current_page -= 1
                st.rerun()

        with page_col:

            st.markdown(
                f"<div style='text-align:center; padding:8px;'>"
                f"<b>Page {current_page}</b>"
                f"</div>",
                unsafe_allow_html=True
            )

        with next_col:

            if st.button(
                "Next →",
                disabled=not has_next,
                use_container_width=True
            ):

                st.session_state.current_page += 1
                st.rerun()


        # =================================================
        # EXPORT
        # =================================================

        st.markdown(
            '<div class="section-heading">📥 Export News</div>',
            unsafe_allow_html=True
        )

        st.caption(
            "Export includes unique articles collected "
            "from pages visited during this session."
        )

        if collected:

            json_col, csv_col = st.columns(2)

            with json_col:

                st.download_button(
                    "⬇ Download JSON",
                    data=export_json(collected),
                    file_name="news_data.json",
                    mime="application/json",
                    use_container_width=True
                )

            with csv_col:

                st.download_button(
                    "⬇ Download CSV",
                    data=export_csv(collected),
                    file_name="news_data.csv",
                    mime="text/csv",
                    use_container_width=True
                )

        else:

            st.info("No articles available to export.")


    except Exception as error:

        st.error(f"Unable to load news: {error}")


# =====================================================
# SEARCH HISTORY
# =====================================================

st.divider()

with st.expander("🕘 View Complete Search History"):

    history = load_search_history()

    if history:

        history_df = pd.DataFrame(history)

        st.dataframe(
            history_df,
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info("No search history available.")

