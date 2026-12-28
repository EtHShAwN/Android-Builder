# cli/parser.py

from typing import Any
from cli.argument import Argument
from cli.registry import ArgumentRegistry
from utils.log import journal


class ArgumentParseExit(Exception):
    def __init__(self, status: int = 0):
        self.status = status
        super().__init__()


class ArgumentParser:
    def __init__(self, registry: ArgumentRegistry):
        self._registry = registry
        self._unmatched_tokens: list[str] = []
        self._matched_args: list[Argument] = []
        self._parsed_options: dict[str, Any] = {}

    def parse(self, argv: list[str]) -> dict[str, Any]:
        self._matched_args.clear()
        self._unmatched_tokens.clear()
        self._parsed_options.clear()

        commandList = []
        optionList = []

        for idx, token in enumerate(argv):
            argument = self._registry.get_by_flag(token)
            if argument is not None:
                journal("debug",f"Argument namespace:{argument.namespace}")
                if argument.namespace == "command":
                    commandList.append(argument)
                elif argument.namespace == "option":
                    optionList.append((argument,argv[idx:]))

                if argument.action == "help":
                    raise ArgumentParseExit(1)
            else:
                self._unmatched_tokens.append(token)
                journal("debug",f"unmatched token:{token}")
        if len(commandList) > 1:
            raise ArgumentParseExit(2)
        elif len(commandList) == 1:
            command = self._parse_command(commandList[0])
            self._parsed_options["command"] = command
        else:
            raise ArgumentParseExit(3)

        if len(optionList) > 0:
            #journal("debug",optionList)
            self._parsed_options["option"] = []
            for option in optionList:
                self._parsed_options["option"].append( self._parse_option(option) )

        return self._parsed_options


    def _parse_command(self, command: Argument) -> dict[str, Any]:
            result: dict[str,Any] = {"name": command.name}

            if command.choices is not None:
                matched_choices: list[str] = []
                for i in range(len(self._unmatched_tokens) - 1, -1, -1):
                    if self._unmatched_tokens[i] in command.choices:
                        matched_choices.append(self._unmatched_tokens.pop(i))
                    
                matched_choices.reverse()
                if not matched_choices:
                    if command.nargs == "?":
                        journal("info",f"Defaulting {command.name} choice to {command.default}") 
                        result["choice"] = command.default
                        return result
                    else:
                        journal("error", f"Command '{command.name}' requires a choice from: {command.choices}")
                        raise ArgumentParseExit(4)
                if len(matched_choices) > 1:
                    journal("error", f"Multiple conflicting choices detected for '{command.name}': {matched_choices}")
                    raise ArgumentParseExit(5)

                result["choice"] = matched_choices[0]
            return result

    def _parse_option(self, option: tuple[Argument, list[str]]) -> dict[str, Any]:
        argument, tokens = option
        result: dict[str, Any] = {"name": argument.name}
        option_values = []

        if isinstance(argument.nargs, int):
            journal("debug", f"{argument.name} need {argument.nargs} argument")

            if len(tokens) - 1 < argument.nargs:
                journal("error",f"expect{argument.nargs} argument receive {len(tokens)-1}")
                raise ArgumentParseExit(6)
            for i in range(1, argument.nargs + 1):
                value = tokens[i]
                if value.isdigit():
                    value = int(value)
                if not isinstance(value, argument.value_type):
                    raise ArgumentParseExit(6)

                journal("debug", f"Matched option value[{i - 1}]:{value}")
                option_values.append(value)

            result["value"] = option_values

        return result
