# cli/registry.py

from utils.log import journal
from cli.argument import Argument


class ArgumentRegistry:
    def __init__(self):
        # Map flags to Argument instances
        self._flag_map: dict[str, Argument] = {}

        # Store arguments keyed by (namespace, name)
        self._arguments: dict[tuple[str, str], Argument] = {}

    def register(self, argument: Argument) -> None:

        # Normalize flags
        flags = argument.flags if isinstance(argument.flags, tuple) else (argument.flags,)

        # Normalize argument identity
        key = (argument.namespace, argument.name)

        # Check duplicate argument
        existing = self._arguments.get(key)

        if existing is not None:
            if existing is argument:
                return

            journal("error", f"Argument '{key}' already registered")
            return

        # Check all flag conflicts first
        for flag_name in flags:
            if flag_name in self._flag_map:
                journal(
                    "error",
                    f"Conflict: flag '{flag_name}' already registered"
                )
                return

        # Register flags
        for flag_name in flags:
            self._flag_map[flag_name] = argument

        # Register argument
        self._arguments[key] = argument

    def get_by_flag(self, flag: str) -> Argument | None:
        return self._flag_map.get(flag)
    def get(self, namespace: str, name: str) -> Argument | None:
        return self._arguments.get((namespace, name))

    def get_all(self) -> list[Argument]:
        return list(self._arguments.values())
        
    # Private Method
    def _check_conflict(self, flag_name: str) -> bool:
        if flag_name in self._flag_map:
            journal("error", f"Conflict: flag '{flag_name}' already registered")
            return True

        return False
