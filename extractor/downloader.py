from urllib.parse import urlparse

import requests


class Downloader:
    """
    Downloads the HTML of a shared ChatGPT conversation.
    """

    DEFAULT_HEADERS = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/138.0.0.0 Safari/537.36"
        )
    }

    VALID_HOSTS = {
        "chatgpt.com",
        "chat.openai.com",
    }

    VALID_PATHS = (
        "/share/",
        "/c/",
        "/g/",
    )

    def __init__(self, timeout=30):

        self.timeout = timeout

        self.session = requests.Session()

        self.session.headers.update(
            self.DEFAULT_HEADERS
        )

    def validate_url(self, url):

        if not isinstance(url, str):

            raise ValueError(
                "Invalid URL."
            )

        url = url.strip()

        if not url:

            raise ValueError(
                "Please enter a URL."
            )

        parsed = urlparse(url)

        if parsed.scheme not in ("http", "https"):

            raise ValueError(
                "URL must begin with http:// or https://"
            )

        host = parsed.netloc.lower().replace(
            "www.",
            ""
        )

        if host not in self.VALID_HOSTS:

            raise ValueError(
                "Only ChatGPT shared conversation URLs are supported."
            )

        if not any(
            parsed.path.startswith(path)
            for path in self.VALID_PATHS
        ):

            raise ValueError(
                "Invalid ChatGPT share URL."
            )

        return url

    def fetch(self, url):

        url = self.validate_url(url)

        response = self.session.get(
            url,
            timeout=self.timeout
        )

        response.raise_for_status()

        return response.text