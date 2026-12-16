from utils.similarity import is_duplicate
class Deduper:
    def run(self, stories: list) -> tuple:
        unique, removed = [], 0
        for s in stories:
            if any(is_duplicate(s, u) for u in unique):
                removed += 1
            else:
                unique.append(s)
        return unique, removed
