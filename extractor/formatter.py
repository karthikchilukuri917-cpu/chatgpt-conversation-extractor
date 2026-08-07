import html
import re


class ConversationFormatter:

    def format(self, messages):

        sections = []

        for message in messages:

            role = message.get(
                "role",
                "Unknown"
            ).upper()

            text = self.clean(
                message.get(
                    "text",
                    ""
                )
            )

            sections.append("=" * 80)
            sections.append(role)
            sections.append("=" * 80)
            sections.append("")
            sections.append(text)
            sections.append("")

        return "\n".join(sections).strip()

    ####################################################################
    # Clean Conversation Text
    ####################################################################

    def clean(self, text):

        if not isinstance(text, str):
            return ""

        ################################################################
        # Decode HTML entities
        ################################################################

        text = html.unescape(text)

        ################################################################
        # Normalize newlines
        ################################################################

        text = text.replace(
            "\r\n",
            "\n"
        )

        text = text.replace(
            "\r",
            "\n"
        )

        ################################################################
        # Remove invisible HTML spaces
        ################################################################

        text = text.replace("\xa0", " ")

        ################################################################
        # Remove leading/trailing spaces from every line
        ################################################################

        cleaned = []

        for line in text.split("\n"):

            cleaned.append(
                line.strip()
            )

        text = "\n".join(cleaned)

        ################################################################
        # Collapse too many blank lines
        ################################################################

        text = re.sub(
            r"\n[ \t]*\n[ \t]*\n+",
            "\n\n",
            text
        )

        ################################################################
        # Remove spaces before blank lines
        ################################################################

        text = re.sub(
            r"[ \t]+\n",
            "\n",
            text
        )

        return text.strip()