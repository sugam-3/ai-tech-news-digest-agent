
import feedparser
from feeds import RSS_FEEDS
from datetime import datetime, timedelta, timezone
import calendar


def fetch_news():
    articles = []
    now = datetime.now(timezone.utc)
    cutoff = now - timedelta(hours=24)

    for source_name, feed_url in RSS_FEEDS.items():
        print(f"\nReading {source_name}...")

        try:
            feed = feedparser.parse(feed_url)

            if feed.bozo and not feed.entries:
                print("Could not read this feed.")
                continue

            count = 0

            for entry in feed.entries[:10]:
                published_time = entry.get("published_parsed") or entry.get("updated_parsed")
                if not published_time:
                    continue
                published_datetime = datetime.fromtimestamp(
                        calendar.timegm(published_time),
                        tz=timezone.utc
                )

                if published_datetime < cutoff:
                    continue

                article = {
                    "source": source_name,
                    "title": entry.get("title", "No title"),
                    "summary": entry.get("summary", ""),
                    "link": entry.get("link", ""),
                    "published": entry.get("published", "Unknown date"),
                }

                articles.append(article)
                count += 1

            print(f"Collected {count} articles.")

        except Exception as error:
            print(f"Error reading {source_name}: {error}")

    # Remove duplicate articles using their links
    unique_articles = []
    seen_links = set()

    for article in articles:
        link = article["link"]

        if link and link not in seen_links:
            seen_links.add(link)
            unique_articles.append(article)

    print("\n------------------------------")
    print(f"Total unique articles: {len(unique_articles)}")
    print("------------------------------")

    return unique_articles


if __name__ == "__main__":
    news = fetch_news()

    print("\nSample collected articles:\n")

    for article in news[:5]:
        print("Source:", article["source"])
        print("Title:", article["title"])
        print("Link:", article["link"])
        print("-" * 50)
