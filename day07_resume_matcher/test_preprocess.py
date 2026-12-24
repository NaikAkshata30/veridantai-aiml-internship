
from preprocess import clean_text


def test_clean_text():
    text = "Python Developer with FASTAPI, Django & PostgreSQL!!!"

    result = clean_text(text)

    assert result == "python developer with fastapi django postgresql"


def test_preserve_technical_terms():
    text = "Experience with C++, C#, Node.js and scikit-learn"

    result = clean_text(text)

    assert "c++" in result
    assert "c#" in result
    assert "node.js" in result
    assert "scikit-learn" in result