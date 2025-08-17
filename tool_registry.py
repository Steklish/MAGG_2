# tool_registry.py
import os
import importlib
from typing import Dict, List
from tools.base import Tool


class ToolRegistry:
    """A registry for discovering and storing tools."""

    def __init__(self, tool_dir: str = "tools"):
        """
        Initializes the tool registry.

        Args:
            tool_dir: The directory to search for tools in.
        """
        self.tools: Dict[str, Tool] = {}
        self.discover_tools(tool_dir)

    def discover_tools(self, tool_dir: str) -> None:
        """
        Discovers tools in the given directory.

        Args:
            tool_dir: The directory to search for tools in.
        """
        for filename in os.listdir(tool_dir):
            if filename.endswith(".py") and not filename.startswith("__"):
                module_name = f"{tool_dir}.{filename[:-3]}"
                module = importlib.import_module(module_name)
                for attr_name in dir(module):
                    attr = getattr(module, attr_name)
                    if (
                        isinstance(attr, type)
                        and issubclass(attr, Tool)
                        and attr is not Tool
                    ):
                        tool_instance = attr()
                        self.tools[tool_instance.name] = tool_instance

    def get_tool(self, name: str) -> Tool:
        """
        Gets a tool by name.

        Args:
            name: The name of the tool.

        Returns:
            The tool instance.
        """
        if name not in self.tools:
            raise ValueError(f"Tool not found: {name}")
        return self.tools[name]

    def get_all_tools(self) -> List[Tool]:
        """
        Gets all available tools.

        Returns:
            A list of all available tools.
        """
        return list(self.tools.values())
