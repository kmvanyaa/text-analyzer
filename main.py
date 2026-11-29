
import re
from collections import Counter


def analyze_text(text: str) -> dict:
    """Analyze text and return basic statistics."""
    words = re.findall(r"\b[\w'-]+\b", text.lower())

    if not words:
        return {
            "characters": len(text),
            "words": 0,
            "unique_words": 0,
            "most_common": None,
        }

    counter = Counter(words)

    return {
        "characters": len(text),
        "words": len(words),
        "unique_words": len(counter),
        "most_common": counter.most_common(1)[0][0],
    }


def main():
    text = "Python is simple. Python is powerful!"
    result = analyze_text(text)

    print("TEXT ANALYSIS REPORT")
    print("--------------------")
    print(f"Characters: {result['characters']}")
    print(f"Words: {result['words']}")
    print(f"Unique words: {result['unique_words']}")
    print(f"Most common word: {result['most_common']}")


if __name__ == "__main__":
    main()
