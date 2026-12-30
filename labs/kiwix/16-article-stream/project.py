from html.parser import HTMLParser
from urllib.parse import urljoin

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


def stream(articles):
    for article in articles:
        parser = Media()
        parser.feed(article["html"])
        parser.close()
        yield {
            "article": article["url"],
            "media": list(
                dict.fromkeys(urljoin(article["url"], s) for s in parser.sources)
            ),
        }


def run(data):
    return list(stream(data["articles"]))


if __name__ == "__main__":
    import json

    print(json.dumps(run(EXAMPLE), indent=2))
