# agent.py
from models.schemas import AgentState, Plan, Reflection, ToolTask
from generator import ObjectGenerator
from colors import (
    Colors,
    HEADER_COLOR,
    ERROR_COLOR,
    INFO_COLOR,
    SUCCESS_COLOR,
    WARNING_COLOR,
)
from tool_registry import ToolRegistry


class Agent:
    """
    An AI agent that can solve complex tasks by planning, executing, and reflecting.
    """

    def __init__(self):
        """
        Initializes the agent with an ObjectGenerator, a ToolRegistry, and an initial state.
        """
        self.generator = ObjectGenerator()
        self.tool_registry = ToolRegistry()
        self.state = AgentState()

    def plan(self, goal: str) -> Plan:
        """
        Creates a plan to achieve a given goal.

        Args:
            goal: The goal to achieve.

        Returns:
            A Plan to achieve the goal.
        """
        print(f"{HEADER_COLOR}Planning to achieve goal:{Colors.RESET} {goal}")
        plan = self.generator.generate(
            pydantic_model=Plan,
            prompt=f"Create a plan to achieve the following goal: {goal}. You can use the following tools: {[tool.name for tool in self.tool_registry.get_all_tools()]}",
            context="The user is a human who wants to achieve a goal. The plan should be a series of simple, actionable steps using the available tools. For the 'calculator' tool, the 'tool_args' should be a dictionary with 'operation', 'a', and 'b' as keys. The 'operation' must be one of 'add', 'subtract', 'multiply', or 'divide'.",
        )
        self.state.plan = plan
        return plan

    def execute(self) -> None:
        """
        Executes the current plan.
        """
        if not self.state.plan:
            print(f"{ERROR_COLOR}No plan to execute.{Colors.RESET}")
            return

        print(f"{HEADER_COLOR}Executing plan:{Colors.RESET} {self.state.plan.goal}")
        for i, task in enumerate(self.state.plan.steps):
            self.state.current_task_index = i
            print(
                f"{INFO_COLOR}Executing task {i + 1}/{len(self.state.plan.steps)}:{Colors.RESET} {task.description}"
            )

            if isinstance(task, ToolTask):
                try:
                    tool = self.tool_registry.get_tool(task.tool_name)
                    result = tool.execute(**task.tool_args)
                    task.tool_output = result
                    task.output = str(result)
                    task.completed = True
                    print(
                        f"{SUCCESS_COLOR}Task completed successfully.{Colors.RESET} Result: {result}"
                    )
                except Exception as e:
                    task.error = str(e)
                    print(f"{ERROR_COLOR}Error executing task:{Colors.RESET} {e}")
            else:
                # For now, we'll just simulate it by marking the task as complete.
                task.completed = True
                print(f"{SUCCESS_COLOR}Task completed.{Colors.RESET}")

        self.state.plan.is_complete = all(
            task.completed for task in self.state.plan.steps
        )
        if self.state.plan.is_complete:
            print(f"{SUCCESS_COLOR}Plan executed successfully.{Colors.RESET}")
        else:
            print(
                f"{WARNING_COLOR}Plan execution finished with some tasks incomplete.{Colors.RESET}"
            )

    def reflect(self) -> Reflection:
        """
        Reflects on the execution of the current plan.

        Returns:
            A Reflection on the execution of the plan.
        """
        if not self.state.plan or not self.state.plan.is_complete:
            raise ValueError("Plan has not been executed yet.")

        print(f"{HEADER_COLOR}Reflecting on plan execution...{Colors.RESET}")
        reflection = self.generator.generate(
            pydantic_model=Reflection,
            prompt="Reflect on the execution of the following plan and provide learnings.",
            context=f"The plan was: {self.state.plan.json()}",
        )
        self.state.history.append(reflection)
        return reflection

    def run(self, goal: str) -> None:
        """
        Runs the agent to achieve a given goal.

        Args:
            goal: The goal to achieve.
        """
        self.plan(goal)
        self.execute()
        if self.state.plan and self.state.plan.is_complete:
            self.reflect()
        print(f"\n{HEADER_COLOR}Agent run complete.{Colors.RESET}")
        print(f"{INFO_COLOR}Final state:{Colors.RESET}")
        print(self.state.model_dump_json(indent=2))
