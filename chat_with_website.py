"""Answer from indexed website pages and cite the URL."""
from __future__ import annotations
import re

def words(text: str) -> set[str]:
    return {word for word in re.findall(r"[a-z0-9]+", text.lower()) if len(word) > 2}

class SiteChat:
    def __init__(self) -> None:
        self.pages: dict[str, str] = {}
    def add(self, url: str, text: str) -> None:
        link = str(url).strip()
        body = str(text).strip()
        if not link.startswith("https://") or not body:
            raise ValueError("https url and page text required")
        if link in self.pages:
            raise ValueError("url already indexed")
        self.pages[link] = body
    def ask(self, question: str) -> dict:
        query = words(question)
        if not query:
            raise ValueError("question required")
        ranked = []
        for url, text in self.pages.items():
            score = len(query & words(text))
            if score:
                ranked.append((score, url, text))
        if not ranked:
            raise LookupError("no indexed page answers that")
        ranked.sort(key=lambda item: (-item[0], item[1]))
        _, url, text = ranked[0]
        sentence = next(part.strip() for part in re.split(r"(?<=[.!?])\s+", text) if words(part) & query)
        return {"answer": sentence, "url": url}

def main() -> None:
    site = SiteChat()
    site.add("https://example.com/docs", "Install the package with pip.")
    print(site.ask("How do I install the package?"))

if __name__ == "__main__":
    main()
