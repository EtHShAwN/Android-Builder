# cli/argument.py
from dataclasses import dataclass
from typing import Any, Callable, Literal


@dataclass(frozen=True)
class Argument:
    name: str
    flags: tuple[str, ...] = ()

    value_type: type = str
    default: Any = None

    required: bool = False
    action: str = "store"
    nargs: int | Literal["?", "*", "+"] | None = None

    choices: tuple | None = None
    validator: Callable | None = None

    help: str = ""
    namespace: str = "option"
    group: str = "general"

    repeatable: bool = False
    metavar: str | None = None
