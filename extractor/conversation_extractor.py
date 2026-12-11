from extractor.downloader import Downloader
from extractor.chatpeek_engine import parse_share_html


class ConversationExtractor:

    def __init__(self):
        self.downloader = Downloader()

    def extract(self, url):

        if not url:
            raise ValueError("Please provide a ChatGPT Share URL.")

        try:
            html = self.downloader.fetch(url)

            if not html:
                raise ValueError("ChatGPT returned an empty response.")

            chat = parse_share_html(html)

            print("EXTRACTED MESSAGE COUNT:", len(chat.replies))
            print("CONVERSATION TITLE:", chat.title)

            if not chat or not chat.replies:
                raise ValueError(
                    "No messages found. The shared conversation "
                    "may be empty or its format may have changed."
                )

            messages = []

            for reply in chat.replies:

                messages.append({
                    "role": reply.type.value.capitalize(),
                    "text": reply.statement
                })

            print(
                f"Successfully extracted {len(messages)} messages."
            )

            return messages

        except Exception as exc:

            print(
                f"Extraction failed: {type(exc).__name__}: {exc}"
            )

            raise
