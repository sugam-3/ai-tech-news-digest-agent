
import os
from datetime import datetime

from dotenv import load_dotenv
from openai import OpenAI

from fetch_news import fetch_news


# Load API settings from .env
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")
model = os.getenv("GROQ_MODEL", "openai/gpt-oss-20b")

if not api_key:
    raise ValueError("GROQ_API_KEY is missing. Check your .env file.")


# Connect to Groq's free API
client = OpenAI(
    api_key=api_key,
    base_url="https://api.groq.com/openai/v1"
)


def generate_digest(articles):

    if len(articles) < 5:
        print("Not enough articles to generate a digest.")
        return None

    # Prepare news for the AI
    news_text = ""

    # Select articles evenly from different news sources
    balanced_articles = []
    source_counts = {}

    for article in articles:
        source = article["source"]

        if source_counts.get(source, 0) < 6:
            balanced_articles.append(article)
            source_counts[source] = source_counts.get(source, 0) + 1

        if len(balanced_articles) >= 30:
            break

    print("\nSelected articles by source:")

    for source, count in source_counts.items():
        print(f"{source}: {count}")

    # Convert selected articles into text for the AI
    for index, article in enumerate(balanced_articles, start=1):

        news_text += (
            f"\nArticle {index}\n"
            f"Source: {article['source']}\n"
            f"Title: {article['title']}\n"
            f"Summary: {article['summary'][:300]}\n"
            f"Published: {article['published']}\n"
            f"URL: {article['link']}\n"
        )

    prompt = f"""
You are an AI technology news analyst and social media content strategist.

Analyze the following RSS articles about technology and AI.

Create exactly FIVE important news digest points.

For each point include:
1. A short, clear headline.
2. A concise explanation of the news.
3. Why it matters to technology professionals or the public.
4. One creative social media post idea a technology brand could publish.
5. The original source name and exact article URL.

Rules:
- Use only information from the supplied articles.
- Never invent facts, headlines, or URLs.
- Do not create duplicate topics.
- Prioritize important and interesting developments.
- If information is unclear, say so.
- Format the result in clean Markdown.
- Include exactly five numbered points.
- Use articles from at least 4 different sources when enough relevant articles are available.
- Select no more than 2 articles from the same source.
- Prioritize news importance and relevance over source popularity.

RSS ARTICLES:
{news_text}
"""

    print("\nGenerating your AI Tech News Digest...\n")

    response = client.chat.completions.create(
        model=model,
        max_completion_tokens=3000,
        messages=[
            {
                "role": "system",
                "content": "You create accurate, useful technology news digests."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.3
    )

    return response.choices[0].message.content


def save_digest(digest):

    os.makedirs("reports", exist_ok=True)

    today = datetime.now().strftime("%Y-%m-%d")
    filename = f"reports/digest_{today}.md"

    with open(filename, "w", encoding="utf-8") as file:
        file.write(f"# AI Tech News Digest - {today}\n\n")
        file.write(digest)

    print(f"\nDigest saved successfully: {filename}")


if __name__ == "__main__":

    articles = fetch_news()

    if articles:
        digest = generate_digest(articles)

        if digest:
            print("\n" + "=" * 60)
            print(digest)
            print("=" * 60)

            save_digest(digest)
