
import re


def clean_text(text: str) -> str:
    """
    Clean text by converting it to lowercase,
    removing unnecessary punctuation, and normalizing spaces.
    """

    # Convert text to lowercase
    text = text.lower()

    # Keep letters, numbers, spaces, and technical characters
    text = re.sub(r"[^a-z0-9+#.\s-]", " ", text)

    # Remove extra whitespace
    text = re.sub(r"\s+", " ", text).strip()

    return text
