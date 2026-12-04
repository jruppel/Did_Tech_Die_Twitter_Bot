from src import game_info

def test_extract_game_details_tech_home(monkeypatch):
    # Keep this test focused on extracting game details.
    monkeypatch.setattr(
        game_info, "nan_time_to_time", lambda value: value
    )
    monkeypatch.setattr(
        game_info, "get_overall_record", lambda value: value
    )

    game = {
        "id": "12345",
        "date": "2026-11-28T00:00:00",
        "time": "2:30 PM",
        "atVs": "vs",
        "opponent": {"title": "ULM"},
        "result": {"postscoreInfo": ""}
    }

    results_data = {
        "resultStatus": "W",
        "boxscore": {
            "home": {
                "id": "LT",
                "name": "Louisiana Tech",
                "score": 24,
                "record": "5-2"
            },
            "away": {
                "id": "ULM",
                "name": "ULM",
                "score": 0,
                "record": "0-7"
            }
        }
    }

    result = game_info.extract_game_details(
        game, "football", results_data
    )

    assert result is not None
    assert result["home_away"] == "vs"
    assert result["game_id"] == "12345"
    assert result["opponent"] == "ULM"
    assert result["result_status"] == "W"
    assert result["team_score"] == "24"
    assert result["opponent_score"] == "0"
    assert result["team_record"] == "5-2"
    assert result["opponent_record"] == "0-7"
    assert result["date"] == "2026-11-28"

def test_extract_game_details_tech_away(monkeypatch):
    monkeypatch.setattr(
        game_info, "nan_time_to_time", lambda value: value
    )
    monkeypatch.setattr(
        game_info, "get_overall_record", lambda value: value
    )

    game = {
        "id": "12346",
        "date": "2026-11-28T00:00:00",
        "time": "6:00 PM",
        "atVs": "at",
        "opponent": {"title": "ULM"},
        "result": {"postscoreInfo": ""}
    }

    results_data = {
        "resultStatus": "L",
        "boxscore": {
            "home": {
                "id": "ULM",
                "name": "ULM",
                "score": 35,
                "record": "6-2"
            },
            "away": {
                "id": "LT",
                "name": "Louisiana Tech",
                "score": 14,
                "record": "4-4"
            }
        }
    }

    result = game_info.extract_game_details(
        game, "football", results_data
    )

    assert result is not None
    assert result["home_away"] == "at"
    assert result["game_id"] == "12346"
    assert result["opponent"] == "ULM"
    assert result["result_status"] == "L"
    assert result["team_score"] == "14"
    assert result["opponent_score"] == "35"
    assert result["team_record"] == "4-4"
    assert result["opponent_record"] == "6-2"
    assert result["date"] == "2026-11-28"


def test_extract_game_details_without_boxscore(monkeypatch):
    monkeypatch.setattr(
        game_info, "nan_time_to_time", lambda value: value
    )
    monkeypatch.setattr(
        game_info, "get_overall_record", lambda value: value
    )

    game = {
        "id": "12347",
        "date": "2026-11-15T00:00:00",
        "time": "2:30 PM",
        "atVs": "vs",
        "opponent": {"title": "Tulane"},
        "result": {
                "teamScore": "1",
                "opponentScore": "4",
                "postscoreInfo": ""
        }
    }

    results_data = {
        "resultStatus": "L",
        "boxscore": None
    }

    result = game_info.extract_game_details(
        game, "womens-bowling", results_data
    )

    assert result is not None
    assert result["home_away"] == "vs"
    assert result["game_id"] == "12347"
    assert result["sport"] == "womens-bowling"
    assert result["opponent"] == "Tulane"
    assert result["result_status"] == "L"
    assert result["team_score"] == "1"
    assert result["opponent_score"] == "4"
    assert result["team_record"] == ""
    assert result["opponent_record"] == ""

def test_extract_game_details_without_final_score(monkeypatch):
    monkeypatch.setattr(
        game_info, "nan_time_to_time", lambda value: value
    )
    monkeypatch.setattr(
        game_info, "get_overall_record", lambda value: value
    )

    game = {
        "id": "12347",
        "date": "2026-11-15T00:00:00",
        "time": "2:30 PM",
        "atVs": "vs",
        "opponent": {"title": "Tulane"},
        "result": {
                "teamScore": "",
                "opponentScore": "",
                "postscoreInfo": ""
        }
    }

    results_data = {
        "resultStatus": "",
        "boxscore": None
    }

    result = game_info.extract_game_details(
        game, "womens-bowling", results_data
    )

    assert result is None


def test_extract_track_score_men():
    result = game_info.extract_track_score(
        "W 2nd; M 3rd", "mens-cross-country"
        )
    assert result == "3rd"

def test_extract_track_score_women():
    result = game_info.extract_track_score(
        "W 2nd; M 3rd", "womens-cross-country"
        )
    assert result == "2nd"

def test_extract_track_score_missing_placement():
    result = game_info.extract_track_score(
        "W 2nd", "mens-cross-country"
    )
    assert result is None