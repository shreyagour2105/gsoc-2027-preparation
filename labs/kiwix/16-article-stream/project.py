from html.parser import HTMLParser
from urllib.parse import urljoin, urlsplit

EXAMPLE = {
    "articles": [
        {
            "url": "https://example.org/a/",
            "html": "<video><source src='clip.mp4'></video>",
        }
    ]
}


class Media(HTMLParser):
    def __init__(self):
        super().__init__()
        self.sources = []
        self.media = None

    def handle_starttag(self, tag, attrs):
        if tag in ("audio", "video"):
            self.media = tag
        if self.media and tag in (self.media, "source"):
            src = dict(attrs).get("src")
            if src and src.strip():
                self.sources.append(src.strip())

    def handle_endtag(self, tag):
        if tag == self.media:
            self.media = None


def media_url(base, source):
    try:
        url = urljoin(base, source)
        parts = urlsplit(url)
        if parts.scheme in {"https", "http"} and parts.hostname:
            return url
    except ValueError:
        return None
    return None


def stream(articles):
    for article in articles:
        parser = Media()
        parser.feed(article["html"])
        parser.close()
        yield {
            "article": article["url"],
            "media": list(
                dict.fromkeys(
                    url for s in parser.sources if (url := media_url(article["url"], s))
                )
            ),
        }


def run(data):
    return list(stream(data["articles"]))


if __name__ == "__main__":
    import json

    print(json.dumps(run(EXAMPLE), indent=2))
