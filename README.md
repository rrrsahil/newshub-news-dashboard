# 📰 NewsHub – News Search & Analytics Dashboard

A Python-based **News Search & Analytics Dashboard** built with Streamlit and powered by NewsAPI. Search for news articles across different topics, explore multiple news sources, analyze article statistics, and export collected news data in JSON and CSV formats.

## 🌐 Live Demo

🚀 **Try NewsHub Online:** [https://newsapp-news-dashboard.streamlit.app/](https://newsapp-news-dashboard.streamlit.app/))

## 📸 Application Preview

![NewsHub Dashboard](screenshots/dashboard.png)

*NewsHub – News Search & Analytics Dashboard*

## 📑 Table of Contents

- [Overview](#-overview)
- [Features](#-features)
- [Dashboard Analytics](#-dashboard-analytics)
- [Technologies Used](#-technologies-used)
- [Project Structure](#-project-structure)
- [Environment Configuration](#-environment-configuration)
- [Installation and Setup](#-installation-and-setup)
- [How to Run](#-how-to-run)
- [Deployment](#-deployment)
- [Security](#-security)
- [Limitations](#-limitations)
- [Future Improvements](#-future-improvements)
- [License](#-license)
- [Author](#-author)

## 📌 Overview

NewsHub is an interactive web application designed to search, collect, explore, and analyze news articles using the NewsAPI service.

Users can search for topics such as Artificial Intelligence, Technology, Business, Science, and other subjects while applying date, language, sorting, and pagination filters.

The application also provides interactive visualizations, source statistics, search history, and downloadable datasets.

The project is organized into separate Python modules to keep the application interface, API integration, configuration, analytics utilities, and data storage logic maintainable.

## ✨ Features

- 🔍 **News Search:** Search articles using custom keywords and topics.
- 📅 **Date Filters:** Filter news using custom start and end dates.
- 🌍 **Language Selection:** Search in English, Hindi, French, German, Spanish, or all available languages supported by the API.
- 📊 **Sorting Options:** Sort articles by latest publication, relevance, or popularity.
- 📄 **Pagination:** Navigate through search results with configurable page sizes.
- 📰 **Article Preview:** Display article titles, descriptions, authors, publication dates, source names, and images when available.
- 📈 **News Source Analytics:** Identify the most frequently appearing news sources.
- 📊 **Interactive Visualizations:** Explore source statistics using Plotly charts.
- 🕘 **Search History:** Save and review recent searches and their applied filters.
- 🔄 **Duplicate Removal:** Avoid collecting duplicate articles using article URLs.
- 📥 **JSON Export:** Download collected news articles in JSON format.
- 📊 **CSV Export:** Export article information into a CSV file.
- ⚙️ **Session Management:** Maintain collected articles and pagination state during an application session.
- 🛡️ **API Error Handling:** Handle network errors, request timeouts, HTTP errors, and invalid API responses.

## 📊 Dashboard Analytics

NewsHub provides an overview of collected news data through the following metrics:

| Metric | Description |
|---|---|
| Total Results | Total matching articles reported by the API |
| Current Page | Currently selected result page |
| Collected News | Unique articles collected during the session |
| News Sources | Number of unique sources represented in collected articles |
| Top News Sources | Most frequently appearing sources |
| Source Breakdown | Article count grouped by news source |

### 📥 Data Export

The application supports two export formats:

| Format | Exported Information |
|---|---|
| JSON | Complete collected article records returned by the API |
| CSV | Article title, author, source, description, publication date, URL, and image URL |

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python 3 | Core programming language |
| Streamlit | Interactive web application and session management |
| Pandas | Data processing and tabular analysis |
| Plotly Express | Interactive charts and visualizations |
| Requests | HTTP requests to NewsAPI |
| NewsAPI | External news article data provider |
| Python Dotenv | Loading environment variables from `.env` |
| Collections | Counting and analyzing news sources |
| JSON | Search history and JSON data export |

## 📂 Project Structure

```text
newshub-news-dashboard/
│
├── app.py                     # Main Streamlit application
├── analyzer.py                # News source and article statistics
├── config.py                  # API configuration and project paths
├── news_api.py                # NewsAPI integration and fetching
├── storage.py                 # Search history, deduplication and exports
│
├── .env                       # Local API credentials (not committed)
├── .env.example               # Environment variable template
├── .gitignore                 # Git ignored files
│
├── requirements.txt           # Python dependencies
├── README.md                  # Project documentation
├── LICENSE                    # MIT License
│
├── screenshots/
│   └── dashboard.png          # Application screenshot
│
└── data/
    └── exports/               # Local generated exports
```

## 🧩 Application Modules

### 1. `app.py` – Main Application

Responsible for the Streamlit user interface and application workflow.

- Page configuration and custom CSS.
- Sidebar search filters.
- News search form and validation.
- API data fetching and session management.
- Dashboard metrics and Plotly charts.
- Article previews and pagination.
- JSON and CSV download functionality.
- Search history display.

### 2. `news_api.py` – API Integration

Handles communication with NewsAPI.

Main function:

```python
fetch_news(
    query,
    from_date=None,
    to_date=None,
    language="en",
    sort_by="publishedAt",
    page=1,
    page_size=20
)
```

Responsibilities:

- Construct API request parameters.
- Fetch news articles.
- Process API responses.
- Handle timeout, HTTP, network, and JSON errors.

### 3. `storage.py` – Data Management

Handles local search history and exported data.

Main functions:

| Function | Purpose |
|---|---|
| `remove_duplicates()` | Removes duplicate articles using URLs |
| `save_search_history()` | Saves search details |
| `load_search_history()` | Loads previously saved searches |
| `export_json()` | Converts articles into JSON |
| `export_csv()` | Converts articles into CSV |

### 4. `analyzer.py` – News Analytics Utilities

Provides reusable functions for analyzing article information.

| Function | Purpose |
|---|---|
| `get_top_sources()` | Returns the top 10 news sources |
| `get_statistics()` | Calculates article, source, and author statistics |

**Note:** This module currently contains reusable analytics functions and is not directly integrated into the main dashboard.

### 5. `config.py` – Configuration Management

Responsible for:

- Loading environment variables.
- Reading the NewsAPI key.
- Defining the NewsAPI endpoint.
- Managing project and data directories.
- Defining default and maximum page sizes.

## 🔐 Environment Configuration

NewsHub requires a valid NewsAPI API key.

### Step 1. Get a NewsAPI API Key

Register with NewsAPI:

[https://newsapi.org/register](https://newsapi.org/register)

Generate your API key from your account dashboard.

### Step 2. Configure Environment Variables

Create a `.env` file in the project root:

```env
NEWS_API_KEY=your_actual_newsapi_key
```

The `.env` file is excluded from Git using `.gitignore`.

For other developers, provide `.env.example`:

```env
NEWS_API_KEY=your_newsapi_key_here
```

## 🚀 Installation and Setup

### Prerequisites

- Python 3.10 or later recommended.
- Git installed on your system.
- A valid NewsAPI API key.
- Internet connection.

### 1. Clone the Repository

```bash
git clone https://github.com/rrrsahil/newshub-news-dashboard.git
```

### 2. Navigate to the Project Directory

```bash
cd newshub-news-dashboard
```

### 3. Create a Virtual Environment

**Windows:**

```bash
python -m venv venv
```

Activate it:

```powershell
venv\Scripts\activate
```

**Linux / macOS:**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure the API Key

Create a `.env` file and add your NewsAPI key:

```env
NEWS_API_KEY=your_actual_newsapi_key
```

### 6. Run the Application

```bash
python -m streamlit run app.py
```

The application will be available locally at:

```text
http://localhost:8501
```

## ☁️ Deployment

NewsHub can be deployed using **Streamlit Community Cloud**.

### Step 1. Push the Project to GitHub

Create a GitHub repository named:

```text
newshub-news-dashboard
```

Upload all required project files except:

- `.env`
- `venv/`
- `__pycache__/`
- `.streamlit/secrets.toml`
- Local `data/` files

### Step 2. Open Streamlit Community Cloud

Visit:

[https://share.streamlit.io/](https://share.streamlit.io/)

Sign in using your GitHub account.

### Step 3. Create a New App

Click **Create app** and select your repository.

Configure:

| Setting | Value |
|---|---|
| Repository | `rrrsahil/newshub-news-dashboard` |
| Branch | `main` |
| Main file path | `app.py` |
| App URL | Choose an available custom subdomain |

### Step 4. Configure Streamlit Secrets

Open **Advanced settings → Secrets**.

Add:

```toml
NEWS_API_KEY = "your_actual_newsapi_key"
```

Save the settings and deploy the application.

The existing `config.py` reads the key using `os.getenv()`. Streamlit's top-level secrets are also exposed as environment variables, so this configuration can work without changing the API-loading code.

### Step 5. Access the Live Application

After successful deployment, Streamlit provides a public application URL:

```text
https://your-app-name.streamlit.app
```

The URL can be shared with other users.

Official deployment documentation:

https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/deploy

## 🔒 Security

- Never upload `.env` or actual API credentials to GitHub.
- Keep API keys in environment variables or Streamlit Secrets.
- Use `.gitignore` to exclude private configuration files.
- Do not expose API keys in application logs or error messages.
- Use `.env.example` to document required environment variables without exposing real credentials.

## ⚠️ Limitations

- News availability and search results depend on the NewsAPI service and its subscription plan.
- API rate limits and usage restrictions may apply.
- Some articles may not contain images, authors, or descriptions.
- Search history is stored in local JSON storage.
- Local application storage on cloud hosting should not be treated as permanent storage. Search history may be lost after a restart or redeployment.
- The current dashboard tracks collected articles during the active application session.
- Persistent multi-user search history requires a database or external persistent storage.

## 🔮 Future Improvements

- Add category-based news browsing.
- Add sentiment analysis for news articles.
- Integrate the existing analytics module into the main dashboard.
- Add advanced filtering and keyword suggestions.
- Implement persistent search history using PostgreSQL or MongoDB.
- Add user authentication and personalized dashboards.
- Add automated news summarization using NLP.
- Introduce scheduled news collection and reporting.
- Add unit and integration tests.
- Improve mobile responsiveness and dashboard customization.

## 📄 License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

## 👨‍💻 Author

**Alok Pandit**

GitHub: [@rrrsahil](https://github.com/rrrsahil)

---

If you find this project useful, consider giving it a ⭐ on GitHub!
