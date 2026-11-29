
from main import analyze_text


def test_word_count():
    result = analyze_text("Hello world")
    assert result["words"] == 2


def test_unique_words():
    result = analyze_text("Python python Java")
    assert result["unique_words"] == 2


def test_most_common_word():
    result = analyze_text("cat dog cat")
    assert result["most_common"] == "cat"


def test_empty_text():
    result = analyze_text("")
    assert result["words"] == 0
    assert result["most_common"] is None


def test_character_count():
    result = analyze_text("Hello")
    assert result["characters"] == 5
