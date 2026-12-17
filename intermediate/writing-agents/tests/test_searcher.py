from agents.searcher import Searcher

def test_search_one_returns_3():
    res = Searcher().search_one("Maratha navy - history")
    assert len(res) == 3
    assert all("title" in r and "snippet" in r for r in res)

def test_parallel_returns_all_queries():
    qs = ["q1", "q2", "q3", "q4"]
    res = Searcher().run_parallel(qs)
    assert set(res.keys()) == set(qs)
    assert sum(len(v) for v in res.values()) == 12
