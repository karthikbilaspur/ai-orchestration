from typing import Callable, cast

from auth import login as _login  # pyright: ignore[reportUnknownVariableType]
from utils import helper as _helper  # pyright: ignore[reportUnknownVariableType]

login: Callable[[str, str], dict[str, object]] = cast(
    Callable[[str, str], dict[str, object]], _login
)
helper: Callable[[], None] = cast(Callable[[], None], _helper)


def main():
    _user: dict[str, object] = login("kabir", "password123")
    helper()
if __name__ == "__main__":
    main()
