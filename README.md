# AI Tech News Digest Agent

An AI-powered technology news automation agent that collects recent news from five technology publications, analyzes the articles using Groq AI, and generates a concise daily digest with explanations, key takeaways, and social media content ideas.

The agent runs automatically using Windows Task Scheduler and saves each generated digest as a Markdown report.

## Features

- **Automated news collection:** Fetches articles from five technology RSS feeds.
- **Recent news filtering:** Prioritizes articles published within the last 24 hours.
- **Duplicate removal:** Removes duplicate articles using their links.
- **Source diversity:** Selects up to six articles per publisher for AI analysis.
- **AI-powered analysis:** Uses Groq API to generate a five-point technology news digest.
- **Content strategy:** Includes a social media post idea for each news story.
- **Source attribution:** Includes original article links.
- **Markdown reports:** Saves generated digests in a dated Markdown file.
- **Daily automation:** Uses Windows Task Scheduler to run the agent automatically.

## Technology Stack

- Python 3.12
- Groq API
- OpenAI Python SDK
- Feedparser
- Python-dotenv
- RSS feeds
- Windows Task Scheduler
- Markdown

## News Sources

The agent collects news from these five publications:

1. [TechCrunch](https://techcrunch.com/)
2. [The Verge](https://www.theverge.com/)
3. [Ars Technica](https://arstechnica.com/)
4. [MIT Technology Review](https://www.technologyreview.com/)
5. [WIRED](https://www.wired.com/)

## How It Works

1. The agent reads the five RSS feeds.
2. It collects recent articles and filters out older or duplicate entries.
3. It selects a balanced collection of articles from different publishers.
4. The selected articles are sent to the Groq AI model.
5. The AI generates exactly five digest points.
6. Each point includes:
   - News headline
   - Explanation
   - Why it matters
   - Social media post idea
   - Original source and article URL
7. The generated digest is saved as a Markdown report.

## Project Structure

```text
ai-tech-news-digest-agent/
│
├── data/
│
├── feeds.py
├── fetch_news.py
├── generate_digest.py
├── run_agent.bat
│
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone git clone https://github.com/sugam-3/ai-tech-news-digest-agent.git
cd ai-tech-news-digest-agent
```

### 2. Create a virtual environment

```bash
py -3.12 -m venv .venv
```

### 3. Activate the virtual environment

```bash
.venv\Scripts\activate.bat
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure your Groq API key

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=openai/gpt-oss-20b
```

Get an API key from [Groq Console](https://console.groq.com/).

Never commit your `.env` file or expose your API key publicly.

### 6. Run the agent

```bash
python generate_digest.py
```

The agent will fetch news, generate the digest, and save the report inside the `reports/` directory.

## Example Output

```text
AI Tech News Digest - YYYY-MM-DD

1. News Headline

   Explanation:
   Brief explanation of the news.

   Why it matters:
   Importance of the development.

   Social media idea:
   A creative post idea for a technology brand.

   Source:
   Original publication and article URL.
```

## Daily Automation

The project supports automatic daily execution through Windows Task Scheduler.

The included `run_agent.bat` file activates the virtual environment and executes the Python agent.

Configure Windows Task Scheduler to run:

```text
run_agent.bat
```

Set the desired daily trigger time and use the project directory as the working directory.

## Environment Variables

| Variable | Description |
|---|---|
| `GROQ_API_KEY` | Your Groq API key |
| `GROQ_MODEL` | Groq model used for digest generation |

## Future Improvements

- News relevance scoring and prioritization
- Improved article summarization and fact verification
- Email delivery of daily digests
- Web dashboard for browsing previous reports
- Support for additional news categories and RSS sources

## Author

**Sugam Luitel**

Computer Engineering Student | Interested in Software Engineering and AI/ML

---

*Built as a practical project to explore Python automation, AI integration, RSS data collection, and automated content generation.*