from agents.scanner import Scanner


def test_scan_sample():
    out = Scanner().run("data/sample_repo")
    assert isinstance(out["file_count"], int)
    assert out["file_count"] >= 3
    assert isinstance(out["total_lines"], int)
    assert out["total_lines"] > 10
