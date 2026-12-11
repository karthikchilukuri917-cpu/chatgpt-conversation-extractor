import json

from extractor.chatpeek_engine import parse_share_html


def test_octane_parser_extracts_messages():
    payload = {
        "label": "Octane Test",
        "rows": [
            {
                "frame": {
                    "role": "user",
                    "text": "Hello"
                },
                "source": None
            },
            {
                "frame": {
                    "role": "assistant"
                },
                "source": {
                    "markdown": "Hello! **How can I help?**",
                    "publicShareId": "test-share-123"
                }
            }
        ]
    }

    html = f"""
    <html>
        <script id="octane-conversation-transcript"
                type="application/json">
            {json.dumps(payload)}
        </script>
    </html>
    """

    chat = parse_share_html(html)

    assert chat.title == "Octane Test"
    assert chat.share_id == "test-share-123"
    assert len(chat.replies) == 2
    assert chat.replies[0].statement == "Hello"
    assert chat.replies[1].statement == "Hello! **How can I help?**"