from extractor.downloader import Downloader
from extractor.chatpeek_engine import parse_share_html


class ConversationExtractor:

    def __init__(self):
        self.downloader = Downloader()

    def extract(self, url):

        html = self.downloader.fetch(url)

        chat = parse_share_html(html)

        print("\n" + "=" * 80)
        print("CHAT DEBUG")
        print("=" * 80)

        for i, reply in enumerate(chat.replies):

            print(f"\nMESSAGE {i + 1}")
            print("ROLE:", reply.type.value)
            print("LENGTH:", len(reply.statement))
            print("-" * 40)
            print(reply.statement)
            print("-" * 40)

        messages = []

        for reply in chat.replies:
            messages.append(
                {
                    "role": reply.type.value.capitalize(),
                    "text": reply.statement
                }
            )

        return messages