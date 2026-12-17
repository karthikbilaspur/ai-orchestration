from utils.progression import next_variation


def test_upgrade():
    logs: list[dict[str, object]] = [
        {"exercise": "High Plank", "value": 90},
        {"exercise": "High Plank", "value": 90},
    ]
    out = next_variation("High Plank", logs)
    assert out["upgrade"] is True and out["next"] == "Shoulder-tap Plank"


def test_stay():
    logs: list[dict[str, object]] = [{"exercise": "High Plank", "value": 60}]
    out = next_variation("High Plank", logs)
    assert out["upgrade"] is False
