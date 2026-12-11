import json
import os
import uuid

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

app.secret_key = os.environ.get(
    "SECRET_KEY",
    "conversation-extractor-secret"
)


extractor = ConversationExtractor()
formatter = ConversationFormatter()
exporter = ConversationExporter()


####################################################################
# Conversation Storage
####################################################################

CONVERSATION_DIR = os.path.join(
    app.instance_path,
    "conversations"
)

os.makedirs(
    CONVERSATION_DIR,
    exist_ok=True
)


def save_conversation(messages):

    conversation_id = str(
        uuid.uuid4()
    )

    file_path = os.path.join(
        CONVERSATION_DIR,
        f"{conversation_id}.json"
    )

    with open(
        file_path,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            messages,
            file,
            ensure_ascii=False
        )

    return conversation_id


def load_conversation(conversation_id):

    if not conversation_id:
        return []


    # Prevent path traversal.
    if os.path.basename(
        conversation_id
    ) != conversation_id:

        return []


    file_path = os.path.join(
        CONVERSATION_DIR,
        f"{conversation_id}.json"
    )


    if not os.path.exists(
        file_path
    ):

        return []


    with open(
        file_path,
        "r",
        encoding="utf-8"
    ) as file:

        return json.load(file)


####################################################################
# Home
####################################################################

@app.route(
    "/",
    methods=["GET", "POST"]
)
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


            ################################################################
            # Extract conversation
            ################################################################

            messages = extractor.extract(
                url
            )


            ################################################################
            # Save conversation on server
            #
            # IMPORTANT:
            # Do NOT store the entire conversation in Flask session.
            ################################################################

            conversation_id = save_conversation(
                messages
            )


            ################################################################
            # Store ONLY the small ID in the session
            ################################################################

            session["conversation_id"] = (
                conversation_id
            )


            ################################################################
            # Format conversation
            ################################################################

            conversation = formatter.format(
                messages
            )


            ################################################################
            # Markdown -> HTML
            ################################################################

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

            print(
                "Extraction error:",
                exc
            )


    return render_template(

        "index.html",

        messages=messages,

        conversation=conversation,

        error=error

    )


####################################################################
# Download Markdown
####################################################################

@app.route(
    "/download/markdown"
)
def download_markdown():

    conversation_id = session.get(
        "conversation_id"
    )


    messages = load_conversation(
        conversation_id
    )


    if not messages:

        return (
            "No conversation available for export.",
            404
        )


    return send_file(

        exporter.markdown_bytes(
            messages
        ),

        as_attachment=True,

        download_name="conversation.md",

        mimetype="text/markdown"

    )


####################################################################
# Download Text
####################################################################

@app.route(
    "/download/text"
)
def download_text():

    conversation_id = session.get(
        "conversation_id"
    )


    messages = load_conversation(
        conversation_id
    )


    if not messages:

        return (
            "No conversation available for export.",
            404
        )


    return send_file(

        exporter.text_bytes(
            messages
        ),

        as_attachment=True,

        download_name="conversation.txt",

        mimetype="text/plain"

    )


####################################################################
# Application Entry Point
####################################################################

if __name__ == "__main__":

    app.run(
        debug=True
    )