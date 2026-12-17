from utils.parser import clean_script, word_count, estimate_read_time

def test_clean_collapses_blanks():
    assert clean_script("a\n\n\n\n\nb") == "a\n\n\nb"

def test_word_count():
    assert word_count("hello world") == 2
    assert word_count("") == 0

def test_read_time():
    assert estimate_read_time("word " * 130) == 1.0
