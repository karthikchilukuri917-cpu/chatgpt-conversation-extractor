from .conversation_parser import ConversationParser
from .downloader import Downloader
from .react_stream import ReactStreamParser

__all__ = ["extract_chat"]


def extract_chat(url: str) -> str:
    """Download and parse a public ChatGPT conversation URL."""
    html = Downloader().fetch(url)
    streams = ReactStreamParser(html).extract()

    if not streams:
        return ""

    return ConversationParser(streams).extract_messages()
