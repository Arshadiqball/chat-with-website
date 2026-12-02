# Chat with Website

Chat with a website you are allowed to read. Every answer comes back with the page URL it used.

People look this up as `chat with website github` when they want source code they can run, read, and change.

## Features

- Index a URL and the text of that page.
- Answers cite the URL.
- A second copy of the same URL is rejected.
- Questions with no overlap get no answer.

## Quick start

```bash
python chat_with_website.py
python test_chat_with_website.py
```

## Example

```python
from chat_with_website import SiteChat
site = SiteChat()
site.add("https://example.com/docs", "Install with pip install example.")
print(site.ask("How do I install it?"))
```

## How it fits together

Save the HTML as text first, then add(url, text). The chat never fetches the network by itself.

## Limits

Pass pages you are allowed to store. This tool does not crawl the public web on its own.

Python 3.11 or newer. The standard library is the only dependency. This repo does not contain API keys.

## License

MIT
