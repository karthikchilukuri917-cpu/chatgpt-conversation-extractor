from io import BytesIO


class ConversationExporter:

    ####################################################################
    # Markdown
    ####################################################################

    def to_markdown(self, messages):

        lines = []

        for message in messages:

            role = message.get(
                "role",
                "Unknown"
            )

            text = message.get(
                "text",
                ""
            )

            lines.append(
                f"## {role}"
            )

            lines.append("")

            lines.append(text)

            lines.append("")
            lines.append("---")
            lines.append("")

        return "\n".join(lines)

    ####################################################################
    # Plain Text
    ####################################################################

    def to_text(self, messages):

        lines = []

        for message in messages:

            role = message.get(
                "role",
                "Unknown"
            )

            text = message.get(
                "text",
                ""
            )

            lines.append("=" * 80)
            lines.append(role.upper())
            lines.append("=" * 80)
            lines.append("")
            lines.append(text)
            lines.append("")

        return "\n".join(lines)

    ####################################################################
    # Bytes
    ####################################################################

    def markdown_bytes(self, messages):

        return BytesIO(

            self.to_markdown(messages).encode(
                "utf-8"
            )

        )

    def text_bytes(self, messages):

        return BytesIO(

            self.to_text(messages).encode(
                "utf-8"
            )

        )