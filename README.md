# MAGG_2

MAGG_2 is a simple and extensible AI agent framework. It is designed to be easy to understand and use, and it can be extended with new tools to solve a wide range of tasks.

## Features

*   **Plan, Execute, Reflect Loop**: The agent follows a simple and powerful plan, execute, reflect loop to solve complex tasks.
*   **Tool Integration**: The agent can use tools to perform actions. New tools can be easily added to the framework.
*   **Pydantic Models**: The agent's state and data structures are defined using Pydantic models, which provides data validation and serialization.
*   **Google Generative AI**: The agent uses Google's Generative AI to generate plans and reflections.

## Getting Started

### Prerequisites

*   Python 3.7+
*   Pip

### Installation

1.  Clone the repository:
    ```bash
    git clone https://github.com/your-username/MAGG_2.git
    ```
2.  Install the dependencies:
    ```bash
    pip install -r requirements.txt
    ```

### Configuration

1.  Create a `.env` file in the root of the project.
2.  Add your Google API key to the `.env` file:
    ```
    GOOGLE_API_KEY=your-api-key
    ```

## Usage

To run the agent, run the `main.py` file:

```bash
python main.py
```

The agent will then plan, execute, and reflect on the goal defined in `main.py`.

## Extending the Agent

To add a new tool to the agent, you need to create a new Python file in the `tools` directory. The file should contain a class that inherits from the `Tool` base class. The class should have the following properties and methods:

*   `name`: The name of the tool.
*   `description`: A description of what the tool does.
*   `execute`: A method that executes the tool with the given arguments.

Here is an example of a simple tool that adds two numbers:

```python
# tools/adder.py
from tools.base import Tool

class AdderTool(Tool):
    """A tool for adding two numbers."""

    @property
    def name(self) -> str:
        return "adder"

    @property
    def description(self) -> str:
        return "A tool for adding two numbers."

    def execute(self, a: float, b: float) -> float:
        """
        Executes the adder tool.

        Args:
            a: The first number.
            b: The second number.

        Returns:
            The sum of the two numbers.
        """
        return a + b
```

Once you have created the tool, the `ToolRegistry` will automatically discover it and make it available to the agent.
