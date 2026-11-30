from src.tweets import get_separator, set_post

def test_get_separator_winloss():
    assert get_separator('W') == "defeats"
    assert get_separator('L') == "defeats"

def test_get_separator_tie():
    assert get_separator('T') == "ties"

def test_get_separator_n():
    assert get_separator('N') == "finished"

def test_get_separator_other():
    assert get_separator('') == "vs"
    assert get_separator('X') == "vs"
    assert get_separator(None) == "vs"

def test_set_post_win():
    result = set_post(
        "🏈",
        "ULM",
        "W",
        24,
        0,
        "defeats",
        "",
        "(5-2)",
        "(0-6)"
    )
    assert result == "No.\n🏈: (5-2) Louisiana Tech defeats (0-6) ULM 24 to 0."

def test_set_post_loss():
    result = set_post(
        "Men's 🏀",
        "LSU",
        "L",
        50,
        90,
        "defeats",
        "",
        "(2-1)",
        "(3-0)"
    )
    assert result == "Yes.\nMen's 🏀: (3-0) LSU defeats (2-1) Louisiana Tech 90 to 50."

def test_set_post_tie():
    result = set_post(
        "⚽",
        "Nicholls",
        "T",
        2,
        2,
        "ties",
        "",
        "(0-0-1)",
        "(0-0-1)"
    )
    assert result == "No.\n⚽: (0-0-1) Louisiana Tech ties (0-0-1) Nicholls 2 to 2."

def test_set_post_other():
    result = set_post(
        "Men's XC 🏃",
        "Sun Belt Conference Championships",
        "N",
        "9th",
        "",
        "finished",
        "",
        "",
        ""
    )
    assert result == "N/A.\nMen's XC 🏃: Louisiana Tech finished 9th at the Sun Belt Conference Championships."

def test_set_post_notes():
    result = set_post(
        "⚾",
        "Ole Miss",
        "L",
        3,
        4,
        "defeats",
        "(6 innings) Ended due to weather",
        "(5-4)",
        "(7-2)"
    )

    assert result == "Yes.\n⚾: (7-2) Ole Miss defeats (5-4) Louisiana Tech 4 to 3 (6 innings) Ended due to weather."