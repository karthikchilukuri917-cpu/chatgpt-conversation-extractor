import re


class ConversationParser:
    """
    Parses the merged React Router stream.

    Responsibilities
    ----------------
    1. Decode escaped characters.
    2. Normalize the stream.
    3. Locate conversation-related data.
    4. Return the cleaned stream for the next parsing stage.
    """

    def __init__(self, stream):

        self.stream = stream

    ####################################################################
    # Public API
    ####################################################################

    def extract(self):

        data = self.decode_stream()

        data = self.normalize_stream(data)

        self.validate(data)

        return data

    ####################################################################
    # Decode
    ####################################################################

    def decode_stream(self):

        data = self.stream

        data = data.replace(
            r"\"",
            '"'
        )

        data = data.replace(
            r"\n",
            "\n"
        )

        data = data.replace(
            r"\t",
            "\t"
        )

        data = data.replace(
            r"\\",
            "\\"
        )

        return data

    ####################################################################
    # Normalize
    ####################################################################

    def normalize_stream(self, data):

        data = re.sub(
            r"\r\n?",
            "\n",
            data
        )

        data = re.sub(
            r"\n{3,}",
            "\n\n",
            data
        )

        return data.strip()

    ####################################################################
    # Validation
    ####################################################################

    def validate(self, data):

        keywords = (

            "mapping",

            "conversation",

            "message",

            "current_node",

            "assistant",

            "user"

        )

        if not any(

            keyword in data

            for keyword in keywords

        ):

            raise RuntimeError(

                "Conversation structure could not be detected."

            )

    ####################################################################
    # Debug Helpers
    ####################################################################

    def preview(self, length=1000):

        return self.extract()[:length]