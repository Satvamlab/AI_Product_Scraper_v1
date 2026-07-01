from urllib.parse import urlparse


def validate_url(url: str) -> str:

    url = url.strip()

    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    return url


def get_domain(url: str) -> str:

    parsed = urlparse(url)

    return parsed.netloc


def get_base_url(url: str) -> str:

    parsed = urlparse(url)

    return f"{parsed.scheme}://{parsed.netloc}"


def clean_text(text: str) -> str:

    if not text:
        return ""

    return " ".join(text.split())