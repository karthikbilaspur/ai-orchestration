from datetime import date
from utils.reports import period_bounds, build_report

def test_quarter_bounds():
    assert period_bounds("quarterly", date(2026, 5, 17)) == (date(2026,4,1), date(2026,6,30))

def test_report_contains_period_and_summary():
    report = build_report([{"date":"2026-12-01","type":"workout","exercise":"Squat","value":10,"unit":"reps"}],
                          {"weekly_plan":[]}, "daily", date(2026,12,1), date(2026,12,1))
    assert "Daily Fitness" in report and "Squat" in report
