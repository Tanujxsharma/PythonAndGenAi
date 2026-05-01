from urllib.parse import urlsplit


def parse_url(url):
    parts = urlsplit(url)
    base_url = f"{parts.scheme}://{parts.netloc}"
    path = parts.path
    return base_url, path

