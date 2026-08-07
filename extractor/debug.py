from pathlib import Path


class Debugger:
    """
    Saves intermediate debugging artifacts.
    """

    def __init__(self, directory: str = "debug"):
        self.directory = Path(directory)
        self.directory.mkdir(exist_ok=True)

    def save_text(self, filename: str, content: str):
        """
        Save text into the debug directory.
        """

        path = self.directory / filename

        path.write_text(
            content,
            encoding="utf-8"
        )

        return path