from agents.calendar_checker import CalendarChecker
MEETINGS=[{"id":"1","title":"A","date":"2026-12-08","start":"10:00","end":"11:00"},{"id":"2","title":"B","date":"2026-12-08","start":"10:30","end":"11:30"}]
def test_finds_clash():
    out = CalendarChecker().run(MEETINGS)
    assert len(out["clashes"])==1
    assert len(out["free_slots"])>=1
def test_no_clash():
    m=[{"id":"1","title":"A","date":"2026-12-08","start":"10:00","end":"11:00"}]
    assert CalendarChecker().run(m)["clashes"]==[]
