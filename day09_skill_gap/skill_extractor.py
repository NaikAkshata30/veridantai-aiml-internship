
import json
import re
from pathlib import Path


DATA_DIR = Path(__file__).parent / "data"


def load_skill_dictionary():
    """Load canonical skills and their accepted aliases."""
    with open(DATA_DIR / "skills.json", encoding="utf-8") as file:
        return json.load(file)



def build_pattern(alias):
    """Build a case-insensitive pattern with safe phrase boundaries."""
    escaped = re.escape(alias)
    escaped = escaped.replace(r"\ ", r"\s+")

    # Do not treat the ".js" in Node.js as JavaScript.
    if alias.lower() == "js":
        pattern = r"(?<![\w.])js(?!\w)"
    else:
        pattern = rf"(?<!\w){escaped}(?!\w)"

    return re.compile(pattern, re.IGNORECASE)




def extract_skills(text, skill_dictionary=None):
    """
    Extract canonical skills from text using dictionary-based matching.
    C and R require clear programming context.
    """
    if skill_dictionary is None:
        skill_dictionary = load_skill_dictionary()

    if not isinstance(text, str) or not text.strip():
        return []

    found_skills = set()

    for canonical_skill, aliases in skill_dictionary.items():

        # Recognize C only in clear programming contexts.
        if canonical_skill == "C":
            c_patterns = [
                r"(?<!\w)c(?![+#\w])\s+programming",
                r"programming\s+(?:in|with)\s+c(?![+#\w])",
                r"c(?![+#\w])\s+language",
                r"\b(?:know|knows|skilled in|proficient in|experience with|experienced in)\s+c(?![+#\w])",
                r"\b(?:and|or)\s+c(?![+#\w])"
            ]

            if any(re.search(p, text, re.IGNORECASE) for p in c_patterns):
                found_skills.add("C")

            continue

        # Recognize R only in explicit programming contexts.
        if canonical_skill == "R":
            r_patterns = [
                r"(?<!\w)r\s+programming",
                r"programming\s+(?:in|with)\s+r(?!\w)",
                r"r\s+language"
            ]

            if any(re.search(p, text, re.IGNORECASE) for p in r_patterns):
                found_skills.add("R")

            continue

        # Go is recognized through "Go language" or "Golang".
        for alias in aliases:
            if build_pattern(alias).search(text):
                found_skills.add(canonical_skill)
                break

    return sorted(found_skills)


if __name__ == "__main__":
    examples = [
        "Python developer using FastAPI and PostgreSQL.",
        "Experienced in C programming and C++.",
        "Built services using C# and Java.",
        "Worked with Go language and Golang.",
        "Used R language for statistical analysis.",
        "The candidate is good at problem solving."
    ]

    for example in examples:
        print(f"\nText: {example}")
        print("Skills:", extract_skills(example))
