# tools/search.py
from tools.base import Tool
from typing import List


class SearchTool(Tool):
    """A tool for searching the web."""

    @property
    def name(self) -> str:
        return "search"

    @property
    def description(self) -> str:
        return "A tool for searching the web. Returns a list of search results."

    def execute(self, query: str) -> List[str]:
        """
        Executes the search tool.

        Args:
            query: The search query.

        Returns:
            A list of search results.
        """
        # In a real-world scenario, this would actually search the web.
        # For now, we'll just return some dummy results.
        return [
            f"Search result for '{query}': The meaning of life is 42.",
            f"Search result for '{query}': How to bake a cake.",
            f"Search result for '{query}': The capital of France is Paris.",
        ]
