from collections.abc import Callable
from typing import cast

from utils.similarity import is_duplicate  # pyright: ignore[reportUnknownVariableType]

_duplicate_check = cast(Callable[[dict[str, object], dict[str, object]], bool], is_duplicate)


class Deduper:
    def run(
        self, stories: list[dict[str, object]]
    ) -> tuple[list[dict[str, object]], int]:
        unique: list[dict[str, object]] = []
        removed = 0
        for s in stories:
            if any(_duplicate_check(s, u) for u in unique):
                removed += 1
            else:
                unique.append(s)
        return unique, removed
