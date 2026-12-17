from utils.progression import next_variation

def test_requires_consecutive_days():
    logs: list[dict[str, object]] = [
        {"date":"2026-12-01","type":"workout","exercise":"High Plank","value":90},
        {"date":"2026-12-03","type":"workout","exercise":"High Plank","value":90},
    ]
    assert not next_variation("High Plank", logs)["upgrade"]

def test_consecutive_days_unlock_upgrade():
    logs: list[dict[str, object]] = [
        {"date":"2026-12-01","type":"workout","exercise":"High Plank","value":90},
        {"date":"2026-12-02","type":"workout","exercise":"High Plank","value":90},
    ]
    assert next_variation("High Plank", logs)["next"] == "Shoulder-tap Plank"
