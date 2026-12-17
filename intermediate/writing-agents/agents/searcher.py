import concurrent.futures
from agents.llm_client import LLMClient

class Searcher:
    """Parallel search. DEMO mode returns mock results. Real mode: plug Tavily/Google here."""
    def __init__(self, client: LLMClient | None = None):
        self.client = client or LLMClient()

    def search_one(self, query: str) -> list[dict[str, str]]:
        # TODO: Replace with Tavily API: tavily_search(query) when DEMO_MODE=False
        # Mock results keep UI + tests working without API keys
        return [
            {"title": f"{query} - Source 1", "snippet": f"Key fact about {query}. Useful for scene authenticity.", "url": "https://example.com/1"},
            {"title": f"{query} - Source 2", "snippet": f"Another detail about {query}. Good for dialogue / setting.", "url": "https://example.com/2"},
            {"title": f"{query} - Source 3", "snippet": f"Visual / cultural detail about {query}.", "url": "https://example.com/3"},
        ]

    def run_parallel(self, queries: list[str]) -> dict[str, list[dict[str, str]]]:
        results: dict[str, list[dict[str, str]]] = {}
        with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
            future_to_q = {ex.submit(self.search_one, q): q for q in queries}
            for fut in concurrent.futures.as_completed(future_to_q):
                q = future_to_q[fut]
                try:
                    results[q] = fut.result()
                except Exception as e:
                    results[q] = [{"title": "Search failed", "snippet": str(e), "url": ""}]
        return results
