from flask import (
    Flask,
    render_template,
    request,
    send_file,
    session
)

import markdown

from extractor.conversation_extractor import ConversationExtractor
from extractor.formatter import ConversationFormatter
from extractor.exporter import ConversationExporter

app = Flask(__name__)

app.secret_key = "conversation-extractor-secret"

extractor = ConversationExtractor()
formatter = ConversationFormatter()
exporter = ConversationExporter()


@app.route("/", methods=["GET", "POST"])
def home():

    conversation = ""
    messages = []
    error = ""

    if request.method == "POST":

        url = request.form.get(
            "url",
            ""
        ).strip()

        try:

            if not url:

                raise ValueError(
                    "Please enter a ChatGPT Share URL."
                )

            messages = extractor.extract(url)

            ####################################################################
            # Save extracted conversation for export
            ####################################################################

            session["messages"] = messages

            conversation = formatter.format(messages)

            markdown_extensions = [

                "fenced_code",
                "tables",
                "nl2br",
                "sane_lists",
                "codehilite"

            ]

            extension_configs = {

                "codehilite": {

                    "linenums": False,
                    "guess_lang": False,
                    "css_class": "highlight"

                }

            }

            for message in messages:

                message["html"] = markdown.markdown(

                    message["text"],

                    extensions=markdown_extensions,

                    extension_configs=extension_configs

                )

        except Exception as exc:

            error = str(exc)

            print(exc)

    return render_template(

        "index.html",

        messages=messages,

        conversation=conversation,

        error=error

    )


####################################################################
# Download Markdown
####################################################################

@app.route("/download/markdown")
def download_markdown():

    messages = session.get(
        "messages",
        []
    )

    return send_file(

        exporter.markdown_bytes(messages),

        as_attachment=True,

        download_name="conversation.md",

        mimetype="text/markdown"

    )


####################################################################
# Download Text
####################################################################

@app.route("/download/text")
def download_text():

    messages = session.get(
        "messages",
        []
    )

    return send_file(

        exporter.text_bytes(messages),

        as_attachment=True,

        download_name="conversation.txt",

        mimetype="text/plain"

    )


if __name__ == "__main__":

    app.run(
        debug=True
    )