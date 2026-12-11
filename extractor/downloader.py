
from urllib.parse import urlparse
import time
import requests


class Downloader:
    """
    Downloads HTML from public ChatGPT shared conversations.
    """

    DEFAULT_HEADERS = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/138.0.0.0 Safari/537.36"
        ),
        "Accept": (
            "text/html,application/xhtml+xml,"
            "application/xml;q=0.9,*/*;q=0.8"
        ),
        "Accept-Language": "en-US,en;q=0.9",
        "Referer": "https://chatgpt.com/",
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

    RETRY_STATUS_CODES = {
        429, 500, 502, 503, 504
    }

    def __init__(self, timeout=45, retries=3):

        self.timeout = timeout
        self.retries = retries

        self.session = requests.Session()

        self.session.headers.update(
            self.DEFAULT_HEADERS
        )

    def validate_url(self, url):

        if not isinstance(url, str):
            raise ValueError("Invalid URL.")

        url = url.strip()

        if not url:
            raise ValueError("Please enter a URL.")

        parsed = urlparse(url)

        if parsed.scheme != "https":
            raise ValueError(
                "Only HTTPS ChatGPT URLs are supported."
            )

        if parsed.hostname not in self.VALID_HOSTS:
            raise ValueError(
                "Only ChatGPT URLs are supported."
            )

        if not any(
            parsed.path.startswith(path)
            for path in self.VALID_PATHS
        ):
            raise ValueError(
                "Invalid ChatGPT conversation URL."
            )

        if parsed.username or parsed.password:
            raise ValueError("Invalid URL.")

        return url

    def fetch(self, url):

        url = self.validate_url(url)

        last_error = None

        for attempt in range(self.retries):

            try:

                response = self.session.get(
                    url,
                    timeout=self.timeout,
                    allow_redirects=True
                )

                print("HTTP STATUS:", response.status_code)
                print("HTML SIZE:", len(response.text))
                print("CONTENT TYPE:", response.headers.get("Content-Type"))
                print("FINAL URL:", response.url)

                if response.status_code in self.RETRY_STATUS_CODES:

                    if attempt < self.retries - 1:

                        delay = 2 ** attempt

                        print(
                            f"ChatGPT returned "
                            f"{response.status_code}. "
                            f"Retrying in {delay}s..."
                        )

                        time.sleep(delay)
                        continue

                response.raise_for_status()

                if not response.text.strip():
                    raise ValueError(
                        "ChatGPT returned an empty page."
                    )

                if len(response.text) < 1000:
                    raise ValueError(
                        "ChatGPT returned an unusually small page. "
                        "The share page may not have loaded correctly."
                    )

                return response.text

            except requests.RequestException as exc:

                last_error = exc

                if attempt < self.retries - 1:

                    time.sleep(2 ** attempt)

                else:
                    raise RuntimeError(
                        f"Unable to fetch ChatGPT conversation "
                        f"after {self.retries} attempts: {exc}"
                    ) from exc

        raise RuntimeError(
            f"Conversation download failed: {last_error}"
        )
