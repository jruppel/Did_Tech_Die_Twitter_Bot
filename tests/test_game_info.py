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
    assert result["game_id"] == "12345"
    assert result["opponent"] == "ULM"
    assert result["result_status"] == "W"
    assert result["team_score"] == "24"
    assert result["opponent_score"] == "0"
    assert result["team_record"] == "5-2"
    assert result["opponent_record"] == "0-7"
    assert result["date"] == "2026-11-28"
