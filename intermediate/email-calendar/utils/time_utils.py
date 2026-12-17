from typing import TypedDict


class Meeting(TypedDict):
    date: str
    start: str
    end: str
    title: str


class Clash(TypedDict):
    a: Meeting
    b: Meeting
    message: str


def to_minutes(t: str) -> int:
    h, m = t.split(":")
    return int(h)*60 + int(m)
def overlaps(a_start: str, a_end: str, b_start: str, b_end: str) -> bool:
    return to_minutes(a_start) < to_minutes(b_end) and to_minutes(b_start) < to_minutes(a_end)
def find_clashes(meetings: list[Meeting]) -> list[Clash]:
    clashes: list[Clash] = []
    for i in range(len(meetings)):
        for j in range(i+1, len(meetings)):
            a, b = meetings[i], meetings[j]
            if a["date"] == b["date"] and overlaps(a["start"], a["end"], b["start"], b["end"]):
                clashes.append({"a": a, "b": b, "message": f"{a['title']} {a['start']}-{a['end']} overlaps {b['title']} {b['start']}-{b['end']}"})
    return clashes
def find_free_slots(meetings: list[Meeting], date: str, work_start: str="09:00", work_end: str="18:00") -> list[dict[str, str]]:
    day = sorted([m for m in meetings if m["date"]==date], key=lambda x: x["start"])
    slots: list[dict[str, str]] = []
    prev_end = work_start
    for m in day:
        if to_minutes(m["start"]) - to_minutes(prev_end) >= 60:
            slots.append({"start": prev_end, "end": m["start"]})
        prev_end = max(prev_end, m["end"], key=lambda t: to_minutes(t))
    if to_minutes(work_end) - to_minutes(prev_end) >= 60:
        slots.append({"start": prev_end, "end": work_end})
    return slots
