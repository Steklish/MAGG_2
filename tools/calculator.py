# tools/calculator.py
from tools.base import Tool


class CalculatorTool(Tool):
    """A tool for performing basic arithmetic operations."""

    @property
    def name(self) -> str:
        return "calculator"

    @property
    def description(self) -> str:
        return "A tool for performing basic arithmetic operations. Supports addition, subtraction, multiplication, and division."

    def execute(self, operation: str, a: float, b: float) -> float:
        """
        Executes the calculator tool.

        Args:
            operation: The operation to perform. Must be one of "add", "subtract", "multiply", or "divide".
            a: The first operand.
            b: The second operand.

        Returns:
            The result of the operation.
        """
        if operation == "add":
            return a + b
        elif operation == "subtract":
            return a - b
        elif operation == "multiply":
            return a * b
        elif operation == "divide":
            if b == 0:
                raise ValueError("Cannot divide by zero.")
            return a / b
        else:
            raise ValueError(f"Unknown operation: {operation}")
