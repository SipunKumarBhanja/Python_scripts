import requests
from bs4 import BeautifulSoup
from collections import Counter
from typing import List

URL = "https://www.python.org"
TIMEOUT = 10


def fetch_latest_articles() -> List[str]:
    try:
        response = requests.get(URL, timeout=TIMEOUT)
        response.raise_for_status()
    except requests.RequestException as e:
        print(f"Request failed: {e}")
        return []

    soup = BeautifulSoup(response.text, "html.parser")

    articles = []
    for item in soup.select(".blog-widget li"):
        anchor = item.find("a")
        if anchor:
            articles.append(anchor.text.strip())

    return articles


def count_word_frequency(titles: List[str]) -> Counter:
    text = " ".join(titles).lower()
    words = text.split()
    return Counter(words)


def main():
    articles = fetch_latest_articles()

    if not articles:
        print("No articles found.")
        return

    print("\nLatest Articles:\n")
    for idx, title in enumerate(articles, start=1):
        print(f"{idx}. {title}")

    print("\nWord Frequency:\n")
    word_count = count_word_frequency(articles)
    for word, count in word_count.most_common():
        print(f"{word}: {count}")


if __name__ == "__main__":
    main()
