import re


class ReactStreamParser:
    """
    Extracts every React Router stream payload from a ChatGPT
    shared conversation page.

    It only collects the raw stream chunks.

    Decoding and conversation parsing are handled by
    separate classes.
    """

    PATTERN = re.compile(
        r'window\.__reactRouterContext\.streamController\.enqueue\((.*?)\);',
        re.DOTALL
    )

    def __init__(self, html):

        self.html = html

    def extract(self):

        matches = self.PATTERN.findall(
            self.html
        )

        streams = []

        for match in matches:

            chunk = match.strip()

            if not chunk:

                continue

            # Remove surrounding quotes if present
            if (
                len(chunk) >= 2
                and chunk[0] == '"'
                and chunk[-1] == '"'
            ):
                chunk = chunk[1:-1]

            streams.append(
                chunk
            )

        return streams

    def merged_stream(self):

        return "\n".join(
            self.extract()
        )