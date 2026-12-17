from agents.orchestrator import FitnessOrchestrator
import json, pathlib
def test_full():
    logs=json.loads(pathlib.Path("data/sample_logs.json").read_text(encoding="utf-8"))
    plan=json.loads(pathlib.Path("data/plan.json").read_text(encoding="utf-8"))
    r=FitnessOrchestrator(logs, plan).run()
    assert r["streak"]["total_workouts"]>=5
    assert "Weekly Report" in r["report"]
