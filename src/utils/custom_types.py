from collections.abc import Awaitable, Callable  # noqa: INP001
from typing import Any

AsyncFunc = Callable[..., Awaitable[Any]]
